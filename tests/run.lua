-- Unit and repository-fence tests for the consolidated LuaJIT tooling.
local script_source = debug.getinfo(1, "S").source:match("^@(.*)$") or "tests/run.lua"
local test_dir = script_source:match("^(.*)/[^/]+$") or "tests"
local candidate_root = test_dir:gsub("/tests$", "")
if candidate_root == test_dir then candidate_root = "." end
-- Compute root from the script path before loading modules.
local root_probe = io.popen("realpath -m -- " .. candidate_root)
local ROOT = root_probe:read("*a"):gsub("%s+$", "")
root_probe:close()
package.path = ROOT .. "/tools/?.lua;" .. package.path
local lib = require("packlib")
local PT = require("packtools")
local encode, decode = lib.json_encode, lib.json_decode

local passed, failed = 0, 0
local function test(name, fn)
  local ok, err = xpcall(fn, debug.traceback)
  if ok then
    passed = passed + 1
    print("ok - " .. name)
  else
    failed = failed + 1
    print("FAIL - " .. name .. "\n" .. tostring(err))
  end
end
local function eq(actual, expected, msg)
  if actual ~= expected then
    error((msg or "assertion") .. ": expected " .. tostring(expected) .. ", got " .. tostring(actual), 2)
  end
end
local function truthy(value, msg)
  if not value then error(msg or "expected truthy value", 2) end
end
local function contains(list, needle)
  for _, item in ipairs(list) do
    if tostring(item):find(needle, 1, true) then return true end
  end
  return false
end
local function raises(fn, pattern)
  local ok, err = pcall(fn)
  if ok then error("expected error matching " .. pattern, 2) end
  if pattern and not tostring(err):find(pattern, 1, true) then
    error("error '" .. tostring(err) .. "' did not match " .. pattern, 2)
  end
  return tostring(err)
end
local function tmpdir()
  local dir = lib.run_capture("mktemp -d -t packtools-test-XXXXXX"):gsub("%s+$", "")
  if dir == "" then error("mktemp failed") end
  return dir
end
local function write(path, data)
  lib.mkdir_p(lib.dirname(path))
  local ok, err = lib.write_file(path, data)
  if not ok then error(err) end
end
local function sha256(data) return lib.sha256(data) end
local function ref(path, client, server)
  return {
    path = path, fileSize = 1,
    hashes = { sha1 = string.rep("b", 40), sha512 = string.rep("a", 128) },
    downloads = lib.json_array({ "https://example.test/" .. path }),
    env = { client = client, server = server },
  }
end

test("validate_pack accepts current repository", function()
  local errors = PT.validate_pack()
  eq(#errors, 0, "validate errors: " .. table.concat(errors, "; "))
end)

test("validate_pins rejects bad side and duplicates", function()
  local policy = {
    external_refs = lib.json_array({ {
      path = "mods/x.jar", side = "BAD", fileSize = 1,
      downloads = lib.json_array({ "https://example.test/x.jar" }),
      hashes = { sha1 = string.rep("a", 40), sha512 = string.rep("b", 128) },
    } }),
    embedded = {},
  }
  local errors = PT.validate_pins(policy)
  truthy(contains(errors, "bad side"), "expected bad side error")
  policy.external_refs[1].side = "BOTH"
  policy.modrinth_split = lib.json_array({ "mods/x.jar", "mods/x.jar" })
  errors = PT.validate_pins(policy)
  truthy(contains(errors, "duplicate paths"), "expected duplicate split error")
  policy.modrinth_split = lib.json_array({ "mods/y.jar" })
  errors = PT.validate_pins(policy)
  truthy(contains(errors, "not an external pin"), "expected split error")
end)

test("validate_pack detects missing and drifted overrides", function()
  local root = tmpdir()
  local source = root .. "/source"
  lib.mkdir_p(source)
  lib.mkdir_p(root .. "/overrides/config")
  lib.mkdir_p(root .. "/defaultconfigs")
  lib.mkdir_p(root .. "/side-overrides/client")
  lib.mkdir_p(root .. "/side-overrides/server")
  lib.mkdir_p(root .. "/modrinth-overrides")
  write(source .. "/export-pins.json", encode({ external_refs = lib.json_array({}), embedded = {} }))
  write(root .. "/overrides/config/extra.toml", "new\n")
  write(source .. "/overrides.sha256", "")
  local errors = PT.validate_pack(source, root .. "/defaultconfigs", root .. "/overrides",
    root .. "/side-overrides", root .. "/modrinth-overrides")
  truthy(contains(errors, "tracked override missing from overrides.sha256"), "missing checksum")
  write(source .. "/overrides.sha256",
    sha256("old") .. "  .pakku/overrides/config/extra.toml\n")
  errors = PT.validate_pack(source, root .. "/defaultconfigs", root .. "/overrides",
    root .. "/side-overrides", root .. "/modrinth-overrides")
  truthy(contains(errors, "tracked override differs from reviewed hash"), "drift")
  lib.remove_tree(root)
end)

test("validate_pack accepts LF checkout for CRLF reviewed digest", function()
  local root = tmpdir()
  local source = root .. "/source"
  lib.mkdir_p(source)
  lib.mkdir_p(root .. "/overrides/config")
  lib.mkdir_p(root .. "/defaultconfigs")
  lib.mkdir_p(root .. "/side-overrides/client")
  lib.mkdir_p(root .. "/side-overrides/server")
  lib.mkdir_p(root .. "/modrinth-overrides")
  write(source .. "/export-pins.json", encode({ external_refs = lib.json_array({}), embedded = {} }))
  write(root .. "/overrides/config/extra.toml", "line\n")
  write(source .. "/overrides.sha256", sha256("line\r\n") .. "  .pakku/overrides/config/extra.toml\n")
  local errors = PT.validate_pack(source, root .. "/defaultconfigs", root .. "/overrides",
    root .. "/side-overrides", root .. "/modrinth-overrides")
  eq(#errors, 0, table.concat(errors, "; "))
  lib.remove_tree(root)
end)

test("stage-public-inputs stages current repository like Python", function()
  local root = tmpdir()
  local output = root .. "/witness"
  local checksums = PT.parse_checksums(lib.read_file(ROOT .. "/pakku/full-source/overrides.sha256"))
  local count, normalized = PT.stage(ROOT, output)
  local count2 = 0
  for _ in pairs(checksums) do count2 = count2 + 1 end
  eq(count, count2, "staged count")
  truthy(normalized <= 61 and normalized >= 0, "normalized count")
  local files = lib.list_files(output)
  eq(#files, count, "staged file count")
  for _, rel in ipairs(files) do
    eq(sha256(lib.read_file(output .. "/" .. rel)), checksums[rel], rel)
  end
  raises(function() PT.stage(ROOT, output) end, "output already exists")
  lib.remove_tree(root)
end)

test("stage-public-inputs restores CRLF and maps vendor/license", function()
  local root = tmpdir()
  write(root .. "/overrides/config/example.toml", "first\nsecond\n")
  write(root .. "/licenses/Example-MIT.txt", "MIT license text")
  write(root .. "/vendor/magiclib/example-mod-1.0.jar", "embedded jar bytes")
  local checksum = table.concat({
    sha256("first\r\nsecond\r\n") .. "  .pakku/overrides/config/example.toml",
    sha256("MIT license text") .. "  .pakku/overrides/mineaeronatics-licenses/Example-MIT.txt",
    sha256("embedded jar bytes") .. "  .pakku/overrides/mods/example-mod-1.0.jar",
  }, "\n") .. "\n"
  write(root .. "/pakku/full-source/overrides.sha256", checksum)
  local out = root .. "/witness"
  local count, normalized = PT.stage(root, out)
  eq(count, 3)
  eq(normalized, 1)
  eq(lib.read_file(out .. "/.pakku/overrides/config/example.toml"), "first\r\nsecond\r\n")
  eq(lib.read_file(out .. "/.pakku/overrides/mods/example-mod-1.0.jar"), "embedded jar bytes")
  lib.remove_tree(root)
end)

test("stage-public-inputs rejects missing source and drifted file", function()
  local root = tmpdir()
  write(root .. "/pakku/full-source/overrides.sha256",
    sha256("missing") .. "  .pakku/overrides/mods/tailcraft-0.1.0-neoforge.1.21.1.jar\n")
  raises(function() PT.stage(root, root .. "/witness") end, "no tracked source")
  lib.remove_tree(root)
  root = tmpdir()
  write(root .. "/overrides/config/example.toml", "changed\n")
  write(root .. "/pakku/full-source/overrides.sha256",
    sha256("reviewed\n") .. "  .pakku/overrides/config/example.toml\n")
  raises(function() PT.stage(root, root .. "/witness") end, "does not match reviewed checksum")
  lib.remove_tree(root)
end)

test("project-exports splits refs and overrides by side", function()
  local root = tmpdir()
  local source = root .. "/source"
  lib.mkdir_p(source)
  local embedded = "embedded jar bytes"
  local external = ref("mods/external.jar", "required", "unsupported")
  external.side = "CLIENT"
  write(source .. "/export-pins.json", encode({
    external_refs = lib.json_array({ external }),
    embedded = { ["mods/embedded.jar"] = lib.sha512(embedded) },
  }))
  local native = root .. "/native.mrpack"
  local index = { files = lib.json_array({
    ref("mods/both.jar", "required", "required"),
    ref("mods/client-only.jar", "required", "unsupported"),
    ref("mods/server-only.jar", "unsupported", "required"),
  }) }
  lib.zip_write(native, lib.json_array({
    { name = "modrinth.index.json", data = encode(index) },
    { name = "overrides/config/common.toml", data = "common" },
    { name = "overrides/config/removed.toml", data = "removed" },
    { name = "client-overrides/config/client.toml", data = "client" },
    { name = "server-overrides/config/server.toml", data = "server" },
    { name = "overrides/mods/embedded.jar", data = embedded },
  }), {})
  local output = root .. "/out"
  PT.project(source, native, output)
  local client = lib.zip_read(output .. "/client.mrpack")
  local server = lib.zip_read(output .. "/server.mrpack")
  local function names(entries)
    local set = {}
    for _, e in ipairs(entries) do set[e.name] = true end
    return set
  end
  local c, s = names(client), names(server)
  truthy(c["modrinth.index.json"] and s["modrinth.index.json"], "index entries")
  truthy(c["overrides/config/client.toml"] and not s["overrides/config/client.toml"], "client overlay")
  truthy(s["overrides/config/server.toml"] and not c["overrides/config/server.toml"], "server overlay")
  truthy(c["overrides/config/common.toml"] and s["overrides/config/common.toml"], "common")
  local cindex
  for _, e in ipairs(client) do if e.name == "modrinth.index.json" then cindex = decode(e.data) end end
  local paths = {}
  for _, f in ipairs(cindex.files) do paths[f.path] = f end
  truthy(paths["mods/both.jar"] and paths["mods/client-only.jar"] and paths["mods/external.jar"], "client refs")
  eq(paths["mods/both.jar"].env.client, "required")
  eq(paths["mods/both.jar"].env.server, "unsupported")
  lib.remove_tree(root)
end)

test("project-exports modrinth projection and embedded checks", function()
  local root = tmpdir()
  local source = root .. "/source"
  lib.mkdir_p(source .. "/.pakku/modrinth-overrides/config")
  local embedded = "embedded jar bytes"
  local external = ref("mods/external.jar", "required", "unsupported")
  external.side = "CLIENT"
  write(source .. "/export-pins.json", encode({
    external_refs = lib.json_array({ external }),
    embedded = { ["mods/embedded.jar"] = lib.sha512(embedded) },
    modrinth_split = lib.json_array({ "mods/external.jar" }),
    modrinth_overrides = lib.json_array({ "config/extra.toml" }),
    modrinth_override_removals = lib.json_array({ "config/removed.toml" }),
  }))
  write(source .. "/.pakku/modrinth-overrides/config/extra.toml", "channel\n")
  local native = root .. "/native.mrpack"
  lib.zip_write(native, lib.json_array({
    { name = "modrinth.index.json", data = encode({ files = lib.json_array({
      ref("mods/both.jar", "required", "required") }) }) },
    { name = "overrides/config/removed.toml", data = "removed" },
    { name = "overrides/mods/embedded.jar", data = embedded },
  }), {})
  local output = root .. "/out"
  PT.project(source, native, output, true)
  local entries = lib.zip_read(output .. "/client.mrpack")
  local set = {}
  for _, e in ipairs(entries) do set[e.name] = e.data end
  truthy(set["overrides/config/extra.toml"] == "channel\n", "channel override")
  truthy(not set["overrides/config/removed.toml"], "removal applied")
  local server_entries = lib.zip_read(output .. "/server.mrpack")
  local server_index
  for _, e in ipairs(server_entries) do
    if e.name == "modrinth.index.json" then server_index = decode(e.data) end
  end
  eq(#server_index.files, 1)
  eq(server_index.files[1].env.server, "required")
  local bad = root .. "/bad"
  local pins = decode(lib.read_file(source .. "/export-pins.json"))
  pins.embedded["mods/embedded.jar"] = string.rep("0", 128)
  write(source .. "/export-pins.json", encode(pins))
  raises(function() PT.project(source, native, bad) end, "embedded JAR")
  lib.remove_tree(root)
end)

test("perf-gate parses client and server fixture logs", function()
  local client = {
    "[29Dec2026 14:00:00.000] [main/INFO] [App/]: starting",
    "[29Dec2026 14:00:30.500] [main/INFO] [swiftboot/]: Main menu ready",
    "[29Dec2026 14:01:00.250] [main/INFO] [swiftboot/]: All resources loaded",
    "[29Dec2026 14:01:02.000] [main/WARN] [ModernFix/]: Game took 276.039 seconds",
    "[29Dec2026 14:01:02.100] [W/WARN] [M/]: Exception loading blockstate definition: 'm:a.json' missing model for variant: 'm:a#x=1'",
    "[29Dec2026 14:01:02.200] [W/WARN] [M/]: Exception loading blockstate definition: 'm:b.json' missing model for variant: 'm:b#x=1'",
    "[29Dec2026 14:01:02.300] [main/ERROR] [Mixin Helper/]: [MixinHelper] Failed to get field MixinConfig.server: server",
    "[29Dec2026 14:01:02.400] [main/WARN] [Mixin Helper/]: [MixinHelper] Failed to record config: bad cast",
    "[29Dec2026 14:01:02.500] [main/INFO] [Mixin Helper/]: [MixinHelper] Blacklisted mixin: a.b.C from x.json",
    "[29Dec2026 14:01:02.600] [main/INFO] [Mixin Helper/]: [MixinHelper] Blacklisted 1 mixin(s) total.",
    "[29Dec2026 14:01:02.700] [main/INFO] [Mixin Helper/]: [MixinHelper] Audit report written to report.json",
    "[29Dec2026 14:01:03.000] [main/ERROR] [mixin/]: InjectionError: Critical injection failure in Foo",
    "[29Dec2026 14:01:04.000] [main/WARN] [swiftboot/]: Skipped a patch of bar",
    "[29Dec2026 14:01:04.500] [main/WARN] [swiftboot/]: Skipped a patch of bar",
    "[29Dec2026 14:01:05.000] [main/WARN] [swiftboot/]: Could not patch baz",
  }
  local server = {
    "[29Dec2026 13:55:55.000] [main/INFO] [App/]: starting",
    "[29Dec2026 13:55:56.000] [main/INFO] [ModernFix/]: Initial datapack load took 10.79 s",
    "[29Dec2026 13:58:26.356] [Server/INFO] [DedicatedServer/]: Done (151.356s)! For help, type \"help\"",
    "[29Dec2026 13:58:26.500] [Server/WARN] [ModernFix/]: Dedicated server took 279.468 seconds to load",
    "[29Dec2026 14:00:20.000] [Server/INFO] [MinecraftServer/]: Stopping server",
    "[29Dec2026 14:00:25.000] [Server/INFO] [ChunkStorage/]: All chunks are saved",
    "[29Dec2026 14:00:26.000] [main/INFO] [Mixin Helper/]: [MixinHelper] Audit report written to report.json",
  }
  local report = PT.analyze_lines(client, "client")
  eq(report.log_lines, #client)
  eq(report.modernfix_game_seconds, 276.039)
  eq(report.all_resources_loaded, true)
  eq(report.all_resources_loaded_elapsed_seconds, 60.25)
  eq(report.swiftboot_menu_elapsed_seconds, 30.5)
  eq(report.missing_model_warnings, 2)
  eq(report.blockstate_exception_lines, 2)
  eq(report.mixinhelper_field_errors, 1)
  eq(report.mixinhelper_record_failures, 1)
  eq(report.mixinhelper_blacklisted_mixin_lines, 2)
  eq(report.mixinhelper_audit_report_written, true)
  eq(report.mixin_errors, 1)
  eq(report.swiftboot_warning_count, 3)
  eq(#report.swiftboot_warnings, 2)
  local sreport = PT.analyze_lines(server, "server")
  eq(sreport.boot_done_seconds, 151.356)
  eq(sreport.modernfix_server_seconds, 279.468)
  eq(sreport.initial_datapack_load_seconds[1], 10.79)
  eq(sreport.clean_stop, true)
  eq(sreport.done_to_saved_seconds, 118.644)
  eq(sreport.mixin_errors, 0)
  local head = { server[1], server[2], server[3], server[4] }
  eq(PT.analyze_lines(head, "server").clean_stop, false)
  local root = tmpdir()
  write(root .. "/client.log", table.concat(client, "\n") .. "\n")
  write(root .. "/server.log", table.concat(server, "\n") .. "\n")
  local code = lib.run_status("luajit " .. lib.shell_quote(ROOT .. "/tools/packtools.lua")
    .. " perf-gate --client-log " .. lib.shell_quote(root .. "/client.log")
    .. " --server-log " .. lib.shell_quote(root .. "/server.log")
    .. " --meta pack=test --output " .. lib.shell_quote(root .. "/receipt.json"))
  eq(code, 0)
  local receipt = decode(lib.read_file(root .. "/receipt.json"))
  eq(receipt.schema_version, 1)
  eq(receipt.meta.pack, "test")
  truthy(#receipt.issues > 0, "issues present")
  code = lib.run_status("luajit " .. lib.shell_quote(ROOT .. "/tools/packtools.lua")
    .. " perf-gate --client-log " .. lib.shell_quote(root .. "/client.log") .. " --fail-on-issues")
  eq(code, 1)
  code = lib.run_status("luajit " .. lib.shell_quote(ROOT .. "/tools/packtools.lua")
    .. " perf-gate --server-log " .. lib.shell_quote(root .. "/server.log")
    .. " --max-server-done-seconds 100 --fail-on-issues")
  eq(code, 1)
  lib.remove_tree(root)
end)

test("audit-versions selection rules", function()
  local function version(id, number, date, game, loaders, kind)
    return { id = id, version_number = number, date_published = date,
      game_versions = lib.json_array(game or { "1.21.1" }),
      loaders = lib.json_array(loaders or { "neoforge" }),
      version_type = kind or "release" }
  end
  local picked = PT.newest_for_target({
    version("fallback", "2.0.0", "2026-09-15T00:00:00Z", { "1.21" }),
    version("exact", "1.0.0", "2026-08-01T00:00:00Z"),
  })
  eq(picked.id, "exact")
  picked = PT.newest_for_target({
    version("old", "1.0.0", "2026-01-01T00:00:00Z"),
    version("new", "0.9.0", "2026-06-01T00:00:00Z"),
  })
  eq(picked.id, "new")
  picked = PT.newest_for_target({
    version("fabric", "9.0.0", "2026-09-01T00:00:00Z", nil, { "fabric" }),
    version("wrong", "9.0.0", "2026-09-01T00:00:00Z", { "1.20.1" }),
    version("good", "1.0.0", "2026-01-01T00:00:00Z"),
  })
  eq(picked.id, "good")
  picked = PT.newest_for_target({
    version("other", "new", "2026-09-01T00:00:00Z", nil, { "optifine" }),
    version("shader", "r5.9.3", "2026-08-01T00:00:00Z", nil, { "iris", "optifine" }),
  }, "1.21.1", "1.21", "iris")
  eq(picked.id, "shader")
  picked = PT.newest_for_target({
    version("beta", "2.0.0", "2026-09-15T00:00:00Z", nil, nil, "beta"),
    version("release", "1.0.0", "2026-08-01T00:00:00Z"),
  })
  eq(picked.id, "release")
  picked = PT.newest_for_target({
    version("beta", "2.0.0", "2026-09-15T00:00:00Z", nil, nil, "beta"),
  })
  eq(picked.id, "beta")
  eq(PT.newest_for_target({
    version("nope", "1.0.0", "2026-01-01T00:00:00Z", { "1.19.2" }),
  }), nil)
end)

test("audit-pakku offline inventory CLI", function()
  local root = tmpdir()
  write(root .. "/pakku.json", encode({ projects = { example = { side = "CLIENT" } } }))
  write(root .. "/pakku-lock.json", encode({ projects = lib.json_array({ {
    slug = { modrinth = "example" }, side = "BOTH", type = "SHADER",
    files = lib.json_array({ {
      type = "modrinth", file_name = "shader.zip", parent_id = "p", id = "v",
      url = "https://cdn.modrinth.com/data/p/versions/v/shader.zip",
    } }),
  } }) }))
  write(root .. "/export-pins.json", encode({
    external_refs = lib.json_array({ { path = "mods/external.jar" } }), embedded = {},
  }))
  local out = lib.run_capture("luajit " .. lib.shell_quote(ROOT .. "/tools/packtools.lua")
    .. " audit-pakku --inventory --source " .. lib.shell_quote(root))
  local rows = decode(out)
  eq(#rows, 2)
  eq(rows[1].filename, "mods/external.jar")
  eq(rows[2].filename, "shader.zip")
  eq(rows[2].loader, "iris")
  lib.remove_tree(root)
end)

test("build-server-zip helpers", function()
  for _, name in ipairs({ "../evil", "mods/../../evil", "/abs/path", "mods\\evil.jar", "C:/evil", "a//b", "" }) do
    raises(function() PT.safe(name) end, "unsafe")
  end
  local entry = { downloads = lib.json_array({ "https://cdn.example.test/mod%2B1%5Btest%5D.jar" }) }
  eq(PT.download_url(entry), "https://cdn.example.test/mod+1[test].jar")
  local root = tmpdir()
  PT.write_overrides(root, { ["config/x.toml"] = "data" })
  eq(lib.read_file(root .. "/config/x.toml"), "data")
  write(root .. "/mods/good.jar", "checked")
  raises(function() PT.write_overrides(root, { ["mods/good.jar"] = "evil" }) end, "overwrite")
  for _, name in ipairs(PT.GENERATED_FILES) do
    raises(function() PT.write_overrides(root, { [name] = "evil" }) end, "generated file")
  end
  lib.remove_tree(root)
end)

test("check fence runs checks and self-test refuses failure", function()
  local root = tmpdir()
  local code = PT.run_checks({
    { label = "first", command = "touch first" },
    { label = "second", command = "touch second" },
  }, root)
  eq(code, 0)
  truthy(lib.exists(root .. "/first") and lib.exists(root .. "/second"), "checks ran")
  code = PT.run_checks({
    { label = "fail", command = "exit 7" },
    { label = "must not run", command = "touch ran" },
  }, root)
  eq(code, 7)
  truthy(not lib.exists(root .. "/ran"), "later check skipped")
  eq(PT.self_test(), 0)
  lib.remove_tree(root)
end)

test("docs links, tools and commands match the Lua CLI", function()
  local living = {
    "README.md", "SERVER-INSTALL.md", "BUILDING.md", "defaultconfigs/README.md",
    "side-overrides/README.md", "mineaero-core/README.md",
    "licenses/CREDITS-AND-TERMS.md", "licenses/OVERRIDE-NOTICES.md",
    "licenses/MagicLib-CORRESPONDING-SOURCE.md",
    "vendor/alternate-current/README.md", "vendor/magiclib/README.md",
    "vendor/tailcraft/README.md",
  }
  for _, rel in ipairs(living) do
    local content = lib.read_file(ROOT .. "/" .. rel)
    truthy(content ~= nil, "missing living doc " .. rel)
    for target in content:gsub("```.-```", ""):gmatch("%[.-%]%(([^%)%s]+)%)") do
      if not target:match("^https?://") and not target:match("^mailto:") then
        local path = target:match("^([^#]+)") or ""
        if path ~= "" then
          local base = lib.dirname(rel == "README.md" and "." or rel)
          local resolved = path:sub(1, 1) == "/" and path or (base .. "/" .. path)
          resolved = lib.run_capture("realpath -m -- " .. lib.shell_quote(ROOT .. "/" .. resolved)):gsub("%s+$", "")
          truthy(resolved ~= "" and (lib.exists(resolved) or lib.is_dir(resolved)),
            rel .. ": broken link " .. target)
        end
      end
    end
    for marker in content:gmatch("([^\n]+)") do
      for _, forbidden in ipairs({ "AGENTS.md", "research/", ".agents/", ".auto/", ".pi/",
          ".codex/", "/var/opencode" .. "-tmp" }) do
        truthy(not marker:find(forbidden, 1, true), rel .. ": forbidden " .. forbidden)
      end
    end
  end
  local readme = lib.read_file(ROOT .. "/README.md")
  truthy(readme:find("luajit tools/packtools.lua validate-pack", 1, true), "README validate command")
  truthy(readme:find("luajit tools/packtools.lua check --self-test", 1, true), "README self-test command")
  truthy(readme:find("luajit tools/packtools.lua check", 1, true), "README check command")
  for _, file in ipairs(lib.list_files(ROOT .. "/tools")) do
    if not file:find("/", 1, true) then truthy(readme:find("tools/" .. file, 1, true), "README missing tools/" .. file) end
  end
end)


test("dye depot asset pack covers all 224 colour blockstates", function()
  local pack = ROOT .. "/side-overrides/client/config/openloader/packs/minea-dye-depot-assets"
  local meta = decode(lib.read_file(pack .. "/pack.mcmeta"))
  eq(meta.pack.pack_format, 34)
  local colors = {
    "maroon", "rose", "coral", "indigo", "navy", "slate", "olive", "amber",
    "beige", "teal", "mint", "aqua", "verdant", "forest", "ginger", "tan",
  }
  local tfmg = {
    "concrete", "concrete_slab", "concrete_stairs", "concrete_wall",
    "rebar_concrete", "rebar_concrete_slab", "rebar_concrete_stairs",
    "rebar_concrete_wall", "liquid_concrete",
  }
  local expected = {}
  local count = 0
  for _, color in ipairs(colors) do
    for _, family in ipairs(tfmg) do
      count = count + 1
      local name = family == "liquid_concrete" and ("liquid_" .. color .. "_concrete.json") or (color .. "_" .. family .. ".json")
      expected[name] = true
    end
    for _, family in ipairs({ "nixie_board", "large_nixie_tube", "shipping_container", "sail", "balloon" }) do
      count = count + 1
      expected[color .. "_" .. family .. ".json"] = true
    end
  end
  local states = {}
  local files = lib.list_files(pack)
  truthy(#files >= 1000, "expected >=1000 pack files, got " .. tostring(#files))
  for _, rel in ipairs(files) do
    local name = rel:match("([^/]+)$")
    if rel:find("blockstates/", 1, true) and name:match("%.json$") then states[name] = true end
    if name:match("%.json$") then
      decode(lib.read_file(pack .. "/" .. rel))
    elseif name:match("%.png$") then
      local data = lib.read_file(pack .. "/" .. rel)
      truthy(data:sub(1, 8) == "\137PNG\r\n\26\n", "bad PNG header " .. rel)
    end
  end
  local state_count = 0
  for name in pairs(states) do
    state_count = state_count + 1
    truthy(expected[name], "unexpected blockstate " .. name)
  end
  eq(state_count, 224, "blockstate count")
  eq(state_count, count, "expected count")
end)

print(string.format("\n%d passed, %d failed", passed, failed))
if failed > 0 then os.exit(1) end
