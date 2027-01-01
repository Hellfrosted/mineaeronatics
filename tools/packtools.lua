#!/usr/bin/env luajit
-- Mineaeronatics consolidated LuaJIT tooling.
-- Subcommands: validate-pack, audit-pakku, build-server-zip, perf-gate,
-- stage-public-inputs, project-exports, magiclib-repack,
-- magiclib-source-bundle, check.

local script_source = debug.getinfo(1, "S").source:match("^@(.*)$") or "tools/packtools.lua"
local script_dir = script_source:match("^(.*)/[^/]+$") or "."
package.path = script_dir .. "/?.lua;" .. package.path
local lib = require("packlib")
local M = {}

local ROOT = lib.realpath(script_dir .. "/..", false) or "."
local json = lib.json
local json_decode, json_encode = lib.json_decode, lib.json_encode
local sha256, sha512 = lib.sha256, lib.sha512
local shell_quote = lib.shell_quote
local is_array = lib.is_array

local function array(...) return lib.json_array({ ... }) end
local function object(t) return lib.json_object(t or {}) end
local function lower(s) return s:lower() end
local function trim(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end
local function printf(fmt, ...) io.write(string.format(fmt, ...)) end
local function eprintf(fmt, ...) io.stderr:write(string.format(fmt, ...)) end

local function read_json(path)
  local data = lib.read_file(path)
  if not data then error("cannot read " .. path) end
  return json_decode(data)
end

local function sorted_keys(t)
  local keys = {}
  for k in pairs(t) do keys[#keys + 1] = k end
  table.sort(keys)
  return keys
end

local function same_set(a, b)
  if #a ~= #b then return false end
  local seen = {}
  for _, v in ipairs(a) do seen[v] = true end
  for _, v in ipairs(b) do if not seen[v] then return false end end
  return true
end

-- ============================================================ validate-pack

local SHA256_RE = "^[0-9a-f]+$"

local function matches_hex(value, length)
  return type(value) == "string" and #value == length and value:match(SHA256_RE) ~= nil
end

local function contains_bad_path_char(path)
  return path:find("\\", 1, true) ~= nil or path:find(":", 1, true) ~= nil or path:find("%z") ~= nil
end

local function safe_path(path, prefix)
  if type(path) ~= "string" or path:sub(1, #prefix) ~= prefix then return false end
  if contains_bad_path_char(path) then return false end
  for part in path:gmatch("[^/]+") do
    if part == "." or part == ".." then return false end
  end
  if path:find("//", 1, true) or path:sub(-1) == "/" then return false end
  return true
end

local function safe_override_path(path)
  if type(path) ~= "string" or #path == 0 or path:sub(1, 1) == "/" then return false end
  if contains_bad_path_char(path) then return false end
  if path:find("//", 1, true) or path:sub(-1) == "/" then return false end
  for part in path:gmatch("[^/]+") do
    if part == "." or part == ".." then return false end
  end
  return true
end

local function is_artifact_url(value)
  if type(value) ~= "string" then return false end
  return value:match("^https://[^/%s]+/%S+$") ~= nil
end

local function validate_pins(policy)
  if type(policy) ~= "table" or type(policy.external_refs) ~= "table"
      or type(policy.embedded) ~= "table" then
    return { "export-pins.json requires an external_refs list and an embedded object" }
  end
  local errors = {}
  local paths = {}
  local function add_err(msg) errors[#errors + 1] = msg end
  for _, pin in ipairs(policy.external_refs) do
    if type(pin) ~= "table" then
      add_err("external pin must be an object: " .. tostring(pin))
    else
      local path = pin.path
      if not safe_path(path, "mods/") or paths[path and lower(path) or ""] then
        add_err("bad or duplicate external pin path: " .. tostring(path))
      else
        paths[lower(path)] = true
      end
      local side = pin.side
      if type(side) ~= "string" or (side ~= "CLIENT" and side ~= "SERVER" and side ~= "BOTH") then
        add_err("bad side on " .. tostring(path) .. ": " .. tostring(side))
      end
      local hashes = pin.hashes
      if type(hashes) ~= "table" or not matches_hex(hashes.sha1, 40)
          or not matches_hex(hashes.sha512, 128) then
        add_err("bad hashes on " .. tostring(path))
      end
      local size = pin.fileSize
      if type(size) ~= "number" or size % 1 ~= 0 or size <= 0 then
        add_err("bad fileSize on " .. tostring(path))
      end
      local downloads = pin.downloads
      if type(downloads) ~= "table" or #downloads ~= 1
          or not is_artifact_url(downloads[1]) then
        add_err("bad downloads on " .. tostring(path) .. ": expected one HTTPS artifact URL")
      end
    end
  end
  local split = policy.modrinth_split
  if split == nil then split = lib.json_array({}) end
  if type(split) ~= "table" or not is_array(split) then
    add_err("modrinth_split must be a list of external pin paths")
    split = {}
  end
  local external = {}
  for _, pin in ipairs(policy.external_refs) do
    if type(pin) == "table" and type(pin.path) == "string" then
      external[pin.path] = pin.path
    end
  end
  local split_paths = {}
  for _, path in ipairs(split) do
    if type(path) ~= "string" then
      add_err("bad modrinth_split entry: " .. tostring(path))
    elseif not external[path] then
      add_err("modrinth_split entry is not an external pin: " .. path)
    end
    if type(path) == "string" then split_paths[#split_paths + 1] = path end
  end
  local split_seen = {}
  for _, path in ipairs(split_paths) do
    if split_seen[lower(path)] then add_err("modrinth_split has duplicate paths") end
    split_seen[lower(path)] = true
  end
  local channel_lists = {}
  for _, key in ipairs({ "modrinth_overrides", "modrinth_override_removals" }) do
    local entries = policy[key]
    if entries == nil then entries = lib.json_array({}) end
    if type(entries) ~= "table" or not is_array(entries) then
      add_err(key .. " must be a list of override paths")
      entries = {}
    end
    local seen = {}
    for _, path in ipairs(entries) do
      if not safe_override_path(path) then
        add_err("bad " .. key .. " entry: " .. tostring(path))
      else
        local first = path:match("^(.-)/") or path
        if lower(first) == "mods" then
          add_err(key .. " entry may not target mods/: " .. path)
        elseif seen[lower(path)] then
          add_err(key .. " has duplicate paths: " .. path)
        else
          seen[lower(path)] = true
        end
      end
    end
    channel_lists[key] = seen
  end
  for key, _ in pairs(channel_lists.modrinth_overrides) do
    if channel_lists.modrinth_override_removals[key] then
      local first = nil
      for k in pairs(channel_lists.modrinth_overrides) do
        if channel_lists.modrinth_override_removals[k] then first = k; break end
      end
      add_err("modrinth_overrides and modrinth_override_removals overlap: " .. tostring(first))
      break
    end
  end
  for path, digest in pairs(policy.embedded) do
    if not safe_path(path, "mods/") or (path and paths[lower(path)]) then
      add_err("bad or duplicate embedded pin path: " .. tostring(path))
    elseif type(path) == "string" then
      paths[lower(path)] = true
    end
    if not matches_hex(digest, 128) then
      add_err("bad sha512 on " .. tostring(path))
    end
  end
  return errors
end

local function tracked_files(base)
  if not lib.is_dir(base) then return {} end
  return lib.list_files(base)
end

local function tracked_modrinth_errors(policy, modrinth_dir)
  local tracked = tracked_files(modrinth_dir)
  local declared = policy.modrinth_overrides
  if declared == nil then declared = {} end
  if type(declared) ~= "table" then declared = {} end
  local declared_paths = {}
  local errors = {}
  local tracked_set = {}
  for _, path in ipairs(tracked) do tracked_set[path] = true end
  local declared_set = {}
  for _, path in ipairs(declared) do
    if type(path) == "string" then
      declared_set[path] = true
      if not tracked_set[path] then
        errors[#errors + 1] = "modrinth_overrides entry missing tracked file: modrinth-overrides/" .. path
      end
    end
  end
  for _, path in ipairs(tracked) do
    if not declared_set[path] then
      errors[#errors + 1] =
        "tracked modrinth override missing from export-pins modrinth_overrides: modrinth-overrides/" .. path
    end
  end
  return errors
end

local function tracked_override_target(path)
  local prefixes = {
    { "modrinth-overrides/", ".pakku/modrinth-overrides/" },
    { "overrides/openloader/minea-recipe-fixes/",
      ".pakku/overrides/config/openloader/packs/minea-recipe-fixes/" },
    { "overrides/openloader/minea-geology-fixes/",
      ".pakku/overrides/config/openloader/packs/minea-geology-fixes/" },
    { "overrides/openloader/minea-sable-fixes/",
      ".pakku/overrides/config/openloader/packs/minea-sable-fixes/" },
    { "overrides/openloader/minea-tag-fixes/",
      ".pakku/overrides/config/openloader/packs/minea-tag-fixes/" },
    { "overrides/", ".pakku/overrides/" },
    { "side-overrides/client/", ".pakku/client-overrides/" },
    { "side-overrides/server/", ".pakku/server-overrides/" },
    { "defaultconfigs/", ".pakku/overrides/defaultconfigs/" },
  }
  for _, pair in ipairs(prefixes) do
    if path:sub(1, #pair[1]) == pair[1] then
      return pair[2] .. path:sub(#pair[1] + 1)
    end
  end
  return nil
end

local function matches_reviewed_digest(path, digest)
  local data = lib.read_file(path)
  if not data then return false end
  if sha256(data) == digest then return true end
  local lf = data:gsub("\r\n", "\n")
  if sha256(lf) == digest then return true end
  return sha256(lf:gsub("\n", "\r\n")) == digest
end

local function parse_checksum_lines(checksum_text, errors)
  local checksums = {}
  local order = {}
  for _, line in ipairs(lib.split_lines(checksum_text)) do
    if line ~= "" then
      local sep_at = line:find("  ", 1, true)
      if not sep_at then
        errors[#errors + 1] = "bad checksum line: " .. string.format("%q", line:sub(1, 80))
      else
        local digest = line:sub(1, sep_at - 1)
        local path = line:sub(sep_at + 2)
        if not matches_hex(digest, 64) then
          errors[#errors + 1] = "bad checksum line: " .. string.format("%q", line:sub(1, 80))
        elseif not safe_path(path, ".pakku/") or path:find("..", 1, true)
            or checksums[lower(path)] then
          errors[#errors + 1] = "bad or duplicate checksum path: " .. tostring(path)
        else
          checksums[lower(path)] = { path = path, digest = digest }
          order[#order + 1] = path
        end
      end
    end
  end
  return checksums, order
end

local function checksum_errors(checksum_text, defaults_dir, overrides_dir, side_dir, modrinth_dir)
  overrides_dir = overrides_dir or (ROOT .. "/overrides")
  side_dir = side_dir or (ROOT .. "/side-overrides")
  modrinth_dir = modrinth_dir or (ROOT .. "/modrinth-overrides")
  local errors = {}
  local checksums, order = parse_checksum_lines(checksum_text, errors)
  if not lib.is_dir(defaults_dir) then
    errors[#errors + 1] = "tracked defaultconfigs directory missing: " .. defaults_dir
  else
    local names = {}
    for _, rel in ipairs(tracked_files(defaults_dir)) do
      if not rel:find("/", 1, true) and rel ~= "README.md" then names[#names + 1] = rel end
    end
    table.sort(names)
    for _, name in ipairs(names) do
      local path = ".pakku/overrides/defaultconfigs/" .. name
      local recorded = checksums[lower(path)]
      if not recorded or recorded.path ~= path then
        errors[#errors + 1] = "shared defaultconfig missing from overrides.sha256: " .. path
      elseif not matches_reviewed_digest(defaults_dir .. "/" .. name, recorded.digest) then
        errors[#errors + 1] = "tracked defaultconfig differs from reviewed hash: " .. name
      end
    end
  end
  local defaults_prefix = ".pakku/overrides/defaultconfigs/"
  for key, rec in pairs(checksums) do
    if key:sub(1, #defaults_prefix) == defaults_prefix then
      local relative = rec.path:sub(#defaults_prefix + 1)
      if relative ~= "README.md" and not lib.exists(defaults_dir .. "/" .. relative) then
        errors[#errors + 1] = "checksum defaultconfig missing tracked reference: " .. relative
      end
    end
  end
  local modrinth_prefix = ".pakku/modrinth-overrides/"
  for key, rec in pairs(checksums) do
    if rec.path:sub(1, #modrinth_prefix) == modrinth_prefix then
      local relative = rec.path:sub(#modrinth_prefix + 1)
      if not lib.exists(modrinth_dir .. "/" .. relative) then
        errors[#errors + 1] = "checksum modrinth override missing tracked reference: " .. relative
      end
    end
  end
  local tracked = {}
  for _, rel in ipairs(tracked_files(overrides_dir)) do
    tracked[#tracked + 1] = { label = "overrides/" .. rel, path = overrides_dir .. "/" .. rel }
  end
  for _, side in ipairs({ "client", "server" }) do
    local base = side_dir .. "/" .. side
    for _, rel in ipairs(tracked_files(base)) do
      tracked[#tracked + 1] = {
        label = "side-overrides/" .. side .. "/" .. rel, path = base .. "/" .. rel }
    end
  end
  for _, rel in ipairs(tracked_files(modrinth_dir)) do
    tracked[#tracked + 1] = { label = "modrinth-overrides/" .. rel, path = modrinth_dir .. "/" .. rel }
  end
  table.sort(tracked, function(a, b) return a.label < b.label end)
  for _, item in ipairs(tracked) do
    local mapped = tracked_override_target(item.label)
    if not mapped then
      errors[#errors + 1] = "tracked override has no staged destination: " .. item.label
    else
      local recorded = checksums[lower(mapped)]
      if not recorded or recorded.path ~= mapped then
        errors[#errors + 1] = "tracked override missing from overrides.sha256: " .. item.label
      elseif not matches_reviewed_digest(item.path, recorded.digest) then
        errors[#errors + 1] = "tracked override differs from reviewed hash: " .. item.label
      end
    end
  end
  return errors
end

local function validate_pack(source, defaults_dir, overrides_dir, side_dir, modrinth_dir)
  source = source or (ROOT .. "/pakku/full-source")
  defaults_dir = defaults_dir or (ROOT .. "/defaultconfigs")
  overrides_dir = overrides_dir or (ROOT .. "/overrides")
  side_dir = side_dir or (ROOT .. "/side-overrides")
  modrinth_dir = modrinth_dir or (ROOT .. "/modrinth-overrides")
  local ok, policy = pcall(read_json, source .. "/export-pins.json")
  local checksum_data = lib.read_file(source .. "/overrides.sha256")
  if not ok or not checksum_data then
    return { "unreadable validation input for " .. source .. ": invalid or missing file" }
  end
  local errors = {}
  for _, e in ipairs(validate_pins(policy)) do errors[#errors + 1] = e end
  for _, e in ipairs(tracked_modrinth_errors(policy, modrinth_dir)) do errors[#errors + 1] = e end
  for _, e in ipairs(checksum_errors(checksum_data, defaults_dir, overrides_dir, side_dir, modrinth_dir)) do
    errors[#errors + 1] = e
  end
  return errors
end

local function validate_pack_cli(argv)
  if #argv ~= 0 then error("unexpected argument: " .. argv[1]) end
  local errors = validate_pack()
  for _, error in ipairs(errors) do eprintf("%s\n", error) end
  if #errors > 0 then
    eprintf("%d configuration error(s)\n", #errors)
    return 1
  end
  printf("export pins and override checksums valid\n")
  return 0
end

M.validate_pins = validate_pins
M.validate_pack = validate_pack
M.matches_reviewed_digest = matches_reviewed_digest
M.tracked_override_target = tracked_override_target

-- ====================================================== stage-public-inputs

local OPENLOADER_PREFIXES = {
  { "overrides/openloader/minea-recipe-fixes/",
    ".pakku/overrides/config/openloader/packs/minea-recipe-fixes/" },
  { "overrides/openloader/minea-geology-fixes/",
    ".pakku/overrides/config/openloader/packs/minea-geology-fixes/" },
  { "overrides/openloader/minea-sable-fixes/",
    ".pakku/overrides/config/openloader/packs/minea-sable-fixes/" },
  { "overrides/openloader/minea-tag-fixes/",
    ".pakku/overrides/config/openloader/packs/minea-tag-fixes/" },
}

local function stage_target(path)
  if path:sub(1, #"modrinth-overrides/") == "modrinth-overrides/" then
    return ".pakku/modrinth-overrides/" .. path:sub(#"modrinth-overrides/" + 1)
  end
  for _, pair in ipairs(OPENLOADER_PREFIXES) do
    if path:sub(1, #pair[1]) == pair[1] then return pair[2] .. path:sub(#pair[1] + 1) end
  end
  if path:sub(1, #"overrides/") == "overrides/" then
    return ".pakku/overrides/" .. path:sub(#"overrides/" + 1)
  end
  if path:sub(1, #"side-overrides/client/") == "side-overrides/client/" then
    return ".pakku/client-overrides/" .. path:sub(#"side-overrides/client/" + 1)
  end
  if path:sub(1, #"side-overrides/server/") == "side-overrides/server/" then
    return ".pakku/server-overrides/" .. path:sub(#"side-overrides/server/" + 1)
  end
  if path:sub(1, #"defaultconfigs/") == "defaultconfigs/" then
    return ".pakku/overrides/defaultconfigs/" .. path:sub(#"defaultconfigs/" + 1)
  end
  return nil
end

local function parse_checksums(text)
  local entries = {}
  local order = {}
  local seen = {}
  for _, line in ipairs(lib.split_lines(text)) do
    if line ~= "" then
      local sep = line:find("  ", 1, true)
      local digest = sep and line:sub(1, sep - 1) or ""
      local path = sep and line:sub(sep + 2) or ""
      local valid = sep and matches_hex(digest, 64) and path:sub(1, #".pakku/") == ".pakku/"
        and not path:find("//", 1, true) and not contains_bad_path_char(path)
      if valid then
        for part in path:gmatch("[^/]+") do
          if part == "." or part == ".." then valid = false; break end
        end
      end
      if not valid then error(string.format("bad checksum line: %q", line:sub(1, 80))) end
      if seen[lower(path)] then error("duplicate checksum path: " .. string.format("%q", path)) end
      seen[lower(path)] = true
      entries[path] = digest
      order[#order + 1] = path
    end
  end
  return entries, order
end

local function vendor_jar(root, name)
  local vendor = root .. "/vendor"
  if name:find("/", 1, true) or not lib.is_dir(vendor) then return nil end
  local matches = {}
  for _, rel in ipairs(lib.list_files(vendor)) do
    if lib.basename(rel) == name then matches[#matches + 1] = vendor .. "/" .. rel end
  end
  table.sort(matches)
  if #matches > 1 then
    error("ambiguous embedded JAR source for .pakku/overrides/mods/" .. name .. ": "
      .. table.concat(matches, ", "))
  end
  return matches[1]
end

local function build_source_map(root, checksums)
  local sources = {}
  local function add(label, source)
    local target = stage_target(label)
    if not target then error("tracked override has no private destination: " .. label) end
    if not checksums[target] then error("tracked override missing from overrides.sha256: " .. label) end
    if sources[target] then error("duplicate tracked source for " .. target .. ": " .. label) end
    sources[target] = source
  end
  for _, rel in ipairs(tracked_files(root .. "/overrides")) do
    add("overrides/" .. rel, root .. "/overrides/" .. rel)
  end
  for _, side in ipairs({ "client", "server" }) do
    local base = root .. "/side-overrides/" .. side
    for _, rel in ipairs(tracked_files(base)) do
      add("side-overrides/" .. side .. "/" .. rel, base .. "/" .. rel)
    end
  end
  for _, rel in ipairs(tracked_files(root .. "/modrinth-overrides")) do
    add("modrinth-overrides/" .. rel, root .. "/modrinth-overrides/" .. rel)
  end
  local defaults = root .. "/defaultconfigs"
  if lib.is_dir(defaults) then
    for _, rel in ipairs(tracked_files(defaults)) do
      if not rel:find("/", 1, true) and rel ~= "README.md" then
        add("defaultconfigs/" .. rel, defaults .. "/" .. rel)
      end
    end
  end
  local missing = {}
  for target, _ in pairs(checksums) do
    if not sources[target] then
      if target:sub(1, #".pakku/overrides/mineaeronatics-licenses/") ==
          ".pakku/overrides/mineaeronatics-licenses/" then
        local candidate = root .. "/licenses/" ..
          target:sub(#".pakku/overrides/mineaeronatics-licenses/" + 1)
        if lib.exists(candidate) then sources[target] = candidate end
      elseif target:sub(1, #".pakku/overrides/mods/") == ".pakku/overrides/mods/" then
        local name = target:sub(#".pakku/overrides/mods/" + 1)
        local candidate = vendor_jar(root, name)
        if candidate then sources[target] = candidate end
      end
      if not sources[target] then
        missing[#missing + 1] = "  " .. target ..
          " (expected a tracked reference, licenses/<name>, or vendor/*/<jar>)"
      end
    end
  end
  if #missing > 0 then
    table.sort(missing)
    error("no tracked source for overrides.sha256 entries:\n" .. table.concat(missing, "\n"))
  end
  return sources
end

local function reviewed_bytes(source, digest, target)
  local data = lib.read_file(source)
  if not data then error("cannot read " .. source) end
  if sha256(data) == digest then return data, false end
  local lf = data:gsub("\r\n", "\n")
  if sha256(lf) == digest then return lf, true end
  local crlf = lf:gsub("\n", "\r\n")
  if sha256(crlf) == digest then return crlf, true end
  error("tracked file " .. source .. " does not match reviewed checksum for " .. target ..
    " (exact, LF and CRLF forms all differ)")
end

local function stage(root, output)
  root = root or ROOT
  if lib.exists(output) or lib.is_dir(output) then error("output already exists: " .. output) end
  local checksum_data = lib.read_file(root .. "/pakku/full-source/overrides.sha256")
  if not checksum_data then error("cannot read overrides.sha256") end
  local checksums, order = parse_checksums(checksum_data)
  local sources = build_source_map(root, checksums)
  local payload = {}
  local normalized = 0
  for _, target in ipairs(order) do
    local data, changed = reviewed_bytes(sources[target], checksums[target], target)
    payload[target] = data
    if changed then normalized = normalized + 1 end
  end
  lib.mkdir_p(output)
  local ok, err = pcall(function()
    for _, target in ipairs(order) do
      local dest = output .. "/" .. target
      lib.mkdir_p(lib.dirname(dest))
      local written, werr = lib.write_file(dest, payload[target])
      if not written then error(werr or ("cannot write " .. dest)) end
    end
  end)
  if not ok then lib.remove_tree(output); error(err) end
  return #order, normalized
end

local function stage_cli(argv)
  local opts = lib.parse_args(argv, { positionals = { "output" } })
  local ok, count, normalized = pcall(stage, ROOT, opts.output)
  if not ok then
    eprintf("stage-public-inputs: %s\n", tostring(count))
    return 1
  end
  printf("staged %d reviewed inputs into %s (%d line endings restored)\n",
    count, opts.output, normalized)
  printf("next: bash tools/build-pakku.sh %s /path/to/pakku-1.5.0.jar NEW_OUTPUT\n", opts.output)
  return 0
end

M.parse_checksums = parse_checksums
M.stage = stage

-- ========================================================== project-exports

local function add_entry(entries, name, value)
  if contains_bad_path_char(name) or name:find("//", 1, true)
      or name:sub(1, 1) == "/" or name:sub(-1) == "/" then
    error("unsafe destination: " .. tostring(name))
  end
  for part in name:gmatch("[^/]+") do
    if part == "." or part == ".." then error("unsafe destination: " .. tostring(name)) end
  end
  local key = lower(name)
  if entries[key] then error("duplicate destination: " .. tostring(name)) end
  entries[key] = { name = name, data = value }
end

local function project_validate_pins(pins)
  if type(pins) ~= "table" or type(pins.external_refs) ~= "table"
      or type(pins.embedded) ~= "table" then
    error("export-pins.json must contain external_refs and embedded objects")
  end
  for _, pin in ipairs(pins.external_refs) do
    if type(pin) ~= "table" then error("invalid external pin: non-object entry") end
    local function invalid()
      error("invalid external pin: " .. json_encode(pin))
    end
    if pin.side ~= "CLIENT" and pin.side ~= "SERVER" and pin.side ~= "BOTH" then invalid() end
    local path, downloads, hashes, file_size, side =
      pin.path, pin.downloads, pin.hashes, pin.fileSize, pin.side
    if type(path) ~= "string" or path:sub(1, #"mods/") ~= "mods/"
        or type(file_size) ~= "number" or file_size % 1 ~= 0 or file_size <= 0
        or type(downloads) ~= "table" or #downloads ~= 1
        or type(downloads[1]) ~= "string"
        or downloads[1]:sub(1, #"https://") ~= "https://"
        or type(hashes) ~= "table"
        or not matches_hex(hashes.sha512, 128)
        or not matches_hex(hashes.sha1, 40) then
      invalid()
    end
  end
  local split = pins.modrinth_split
  if split == nil then split = lib.json_array({}) end
  if type(split) ~= "table" or not is_array(split) then
    error("export-pins.json modrinth_split must be a list of paths")
  end
  local seen_split = {}
  for _, path in ipairs(split) do
    if type(path) ~= "string" then
      error("export-pins.json modrinth_split must be a list of paths")
    end
    if seen_split[path] then error("export-pins.json modrinth_split has duplicate paths") end
    seen_split[path] = true
  end
  local external_paths = {}
  for _, pin in ipairs(pins.external_refs) do
    if type(pin) == "table" and type(pin.path) == "string" then external_paths[pin.path] = true end
  end
  for _, path in ipairs(split) do
    if not external_paths[path] then
      error("modrinth_split entry is not an external pin: " .. string.format("%q", path))
    end
  end
  local channel_entries = {}
  for _, key in ipairs({ "modrinth_overrides", "modrinth_override_removals" }) do
    local entries = pins[key]
    if entries == nil then entries = lib.json_array({}) end
    if type(entries) ~= "table" or not is_array(entries) then
      error("export-pins.json " .. key .. " has an invalid override path")
    end
    local seen = {}
    for _, path in ipairs(entries) do
      if not safe_override_path(path) then
        error("export-pins.json " .. key .. " has an invalid override path")
      end
      local first = path:match("^(.-)/") or path
      if lower(first) == "mods" then
        error("export-pins.json " .. key .. " may not target mods/")
      end
      if seen[lower(path)] then error("export-pins.json " .. key .. " has duplicate paths") end
      seen[lower(path)] = true
    end
    channel_entries[key] = seen
  end
  for key in pairs(channel_entries.modrinth_overrides) do
    if channel_entries.modrinth_override_removals[key] then
      error("export-pins.json modrinth_overrides and modrinth_override_removals overlap")
    end
  end
end

local function native_refs(index)
  if type(index) ~= "table" then error("native Modrinth index must be a JSON object") end
  local files = index.files
  if type(files) ~= "table" or not is_array(files) then
    error("native Modrinth index files must be a list")
  end
  local refs = {}
  for _, ref in ipairs(files) do
    if type(ref) ~= "table" or type(ref.path) ~= "string" then
      error("invalid native ref: " .. tostring(ref))
    end
    local env = ref.env
    if type(env) ~= "table" or env.client == nil or env.server == nil then
      error("unsupported native env: " .. tostring(ref))
    end
    local count = 0
    for _ in pairs(env) do count = count + 1 end
    if count ~= 2 or (env.client ~= "required" and env.client ~= "unsupported")
        or (env.server ~= "required" and env.server ~= "unsupported") then
      error("unsupported native env: " .. tostring(ref))
    end
    local membership = {}
    if env.client == "required" then membership.client = true end
    if env.server == "required" then membership.server = true end
    refs[#refs + 1] = { ref = ref, membership = membership }
  end
  return refs
end

local function copy_table(value)
  if type(value) ~= "table" then return value end
  local out = {}
  for k, v in pairs(value) do out[k] = copy_table(v) end
  local mt = getmetatable(value)
  if mt then setmetatable(out, mt) end
  return out
end

local function project(source, native, output, modrinth_target)
  local ok, pins = pcall(read_json, source .. "/export-pins.json")
  if not ok then error("invalid export-pins.json in " .. source) end
  project_validate_pins(pins)
  local split = {}
  if modrinth_target then
    for _, path in ipairs(pins.modrinth_split or {}) do split[path] = true end
  end
  local modrinth_entries = {}
  local modrinth_removals = {}
  if modrinth_target then
    for _, path in ipairs(pins.modrinth_overrides or {}) do
      local file = source .. "/.pakku/modrinth-overrides/" .. path
      local data = lib.read_file(file)
      if not data then error("missing modrinth override: " .. path) end
      modrinth_entries[#modrinth_entries + 1] = { path = path, data = data }
    end
    for _, path in ipairs(pins.modrinth_override_removals or {}) do
      modrinth_removals[#modrinth_removals + 1] = path
    end
  end
  local native_entries = lib.zip_read(native)
  local names = {}
  local archive = {}
  for _, entry in ipairs(native_entries) do
    if entry.name:sub(-1) ~= "/" then
      if archive[entry.name] then error("duplicate native ZIP entries") end
      archive[entry.name] = entry.data
      names[#names + 1] = entry.name
    end
  end
  local index_ok, index = pcall(function()
    if not archive["modrinth.index.json"] then error("missing index") end
    return json_decode(archive["modrinth.index.json"])
  end)
  if not index_ok then error("invalid Modrinth index in " .. native) end
  local overlays = {}
  for _, name in ipairs(names) do
    if name ~= "modrinth.index.json" then
      overlays[#overlays + 1] = { name = name, data = archive[name] }
    end
  end
  local refs = native_refs(index)
  for _, pin in ipairs(pins.external_refs) do
    if not split[pin.path] then
      local ref = copy_table(pin)
      local side = ref.side
      ref.side = nil
      local membership = {}
      if side == "CLIENT" then membership.client = true
      elseif side == "SERVER" then membership.server = true
      else membership.client = true; membership.server = true end
      refs[#refs + 1] = { ref = ref, membership = membership }
    end
  end
  local results = {}
  for _, side in ipairs({ "client", "server" }) do
    local files, entries = {}, {}
    for _, item in ipairs(refs) do
      if item.membership[side] then
        add_entry(entries, item.ref.path, nil)
        local copied = copy_table(item.ref)
        copied.env = { client = side == "client" and "required" or "unsupported",
          server = side == "server" and "required" or "unsupported" }
        files[#files + 1] = copied
      end
    end
    local embedded = {}
    for _, overlay in ipairs(overlays) do
      local prefix, rest = overlay.name:match("^([^/]+)/(.*)$")
      if not prefix or (prefix ~= "overrides" and prefix ~= "client-overrides"
          and prefix ~= "server-overrides") then
        error("unknown native archive entry: " .. overlay.name)
      end
      if prefix == "overrides" or prefix == side .. "-overrides" then
        add_entry(entries, rest, overlay.data)
        if rest:lower():sub(-4) == ".jar" then
          embedded[rest] = sha512(overlay.data)
        end
      end
    end
    local pin_embedded = pins.embedded
    local match = true
    for k, v in pairs(embedded) do
      if pin_embedded[k] ~= v then match = false; break end
    end
    for k, _ in pairs(pin_embedded) do
      if embedded[k] == nil then match = false; break end
    end
    if not match then
      error(side .. ": embedded JAR paths or hashes differ from approved pins")
    end
    if modrinth_target then
      for _, item in ipairs(modrinth_entries) do
        entries[lower(item.path)] = { name = item.path, data = item.data }
      end
      for _, path in ipairs(modrinth_removals) do
        if not entries[lower(path)] then
          error("modrinth override removal not found: " .. path)
        end
        entries[lower(path)] = nil
      end
    end
    table.sort(files, function(a, b) return a.path < b.path end)
    local manifest = copy_table(index)
    manifest.files = files
    results[side] = { manifest = manifest, entries = entries }
  end
  if lib.exists(output) or lib.is_dir(output) then error("output exists: " .. output) end
  lib.mkdir_p(output)
  for _, side in ipairs({ "client", "server" }) do
    local result = results[side]
    local zip_entries = { {
      name = "modrinth.index.json",
      data = json_encode(result.manifest, { sort_keys = true }),
    } }
    local values = {}
    for _, item in pairs(result.entries) do
      if item.data ~= nil then values[#values + 1] = item end
    end
    table.sort(values, function(a, b) return a.name < b.name end)
    for _, item in ipairs(values) do
      zip_entries[#zip_entries + 1] = { name = "overrides/" .. item.name, data = item.data }
    end
    lib.zip_write(output .. "/" .. side .. ".mrpack", zip_entries, {})
  end
end

local function project_cli(argv)
  local opts = lib.parse_args(argv, {
    flags = { ["--modrinth-target"] = { key = "modrinth_target", kind = "bool" } },
    positionals = { "source", "native", "output" },
  })
  local ok, err = pcall(project, opts.source, opts.native, opts.output,
    opts.modrinth_target == true)
  if not ok then eprintf("packtools: %s\n", tostring(err)); return 1 end
  return 0
end

M.project = project
M.project_validate_pins = project_validate_pins
M.native_refs = native_refs

-- ======================================================== build-server-zip

local NEOFORGE_VERSION = "21.1.269"
local INSTALLER_URL = "https://maven.neoforged.net/releases/net/neoforged/neoforge/"
  .. NEOFORGE_VERSION .. "/neoforge-" .. NEOFORGE_VERSION .. "-installer.jar"
local INSTALLER_SHA256 = "055acc0e97ab089923f47359a3d1395e11a5e571fe152ace0af1f27745d3696c"
local EXCLUDED_PREFIXES = { "cache/", "logs/", "crash-reports/", "world/", "backups/" }
local GENERATED_FILES = { "server.properties", "user_jvm_args.txt", "start.sh", "start.bat" }
local EXCLUDED_FILES = {
  ["eula.txt"] = true, ["banned-ips.json"] = true, ["banned-players.json"] = true,
  ["ops.json"] = true, ["whitelist.json"] = true, ["usercache.json"] = true,
  ["usernamecache.json"] = true,
}
local SERVER_PROPERTIES = [[# Minecraft server properties.
# Pack: Mineaeronatics. Edit freely; this file is a starting point, not a pinned artifact.
allow-flight=true
enforce-secure-profile=true
enable-command-block=false
difficulty=normal
gamemode=survival
level-name=world
level-type=minecraft\:normal
max-players=15
max-tick-time=180000
motd=Mineaeronatics
online-mode=true
player-idle-timeout=0
prevent-proxy-connections=false
pvp=true
server-ip=
server-port=25565
simulation-distance=8
spawn-protection=16
sync-chunk-writes=true
view-distance=12
white-list=true
]]
local START_SH = [[#!/usr/bin/env sh
# Start the Mineaeronatics dedicated server.
# Reads JVM arguments from user_jvm_args.txt; edit that file to set memory.
# Accepting the Minecraft EULA is your responsibility: review https://aka.ms/MinecraftEULA
# and set eula=true in eula.txt before the first start.
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/]]
  .. NEOFORGE_VERSION .. [[/unix_args.txt "$@"
]]
local START_BAT = [[@echo off
rem Start the Mineaeronatics dedicated server.
rem Edit user_jvm_args.txt to set memory. Accept the Minecraft EULA yourself before starting.
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/]]
  .. NEOFORGE_VERSION .. [[/win_args.txt %*
pause
]]
local USER_JVM_ARGS = [[# JVM arguments for the dedicated server.
# A modded server needs roughly 8 GB at ~650 mods (6 GB OOMs during datapack load, verified
# 2026-12-13).
# -Xms and -Xmx should match to avoid resize stalls.
-Xms8G
-Xmx8G
# Interim Java4Shell (CVE-2026-114938) mitigation for OpenJDK HotSpot.
-XX:-UseBASE64Intrinsics
# spark 1.10.124 reads its temp-dir switch only from this system property, not from
# config/spark/config.json; keep spark temp files in the OS temp directory.
-Dspark.useOsTmpDir=true
]]

local function safe_name(name)
  if type(name) ~= "string" or name == "" or name:sub(1, 1) == "/"
      or name:find("\\", 1, true) or name:find(":", 1, true)
      or name:find("//", 1, true) or name:sub(-1) == "/" then
    error("unsafe path: " .. string.format("%q", tostring(name)))
  end
  for part in name:gmatch("[^/]+") do
    if part == "." or part == ".." then error("unsafe path: " .. string.format("%q", name)) end
  end
  return name
end

local function download_url(entry)
  local decoded = lib.percent_decode(entry.downloads[1])
  return lib.percent_encode(decoded, "/:@!$&'()*+,;=~[]")
end

local function fetch(url, path, algorithm, digest)
  local tmp = path .. ".part"
  local command = "curl -g -fsSL --retry 3 -A " .. shell_quote("Mineaeronatics server-zip builder")
    .. " -o " .. shell_quote(tmp) .. " -- " .. shell_quote(url)
  local code = lib.run_status(command)
  if code ~= 0 then
    os.remove(tmp)
    error("download failed: " .. url)
  end
  local data = lib.read_file(tmp)
  if not data then os.remove(tmp); error("download failed: " .. url) end
  local actual = algorithm == "sha256" and sha256(data) or sha512(data)
  if actual ~= digest then
    os.remove(tmp)
    error("checksum mismatch for " .. url)
  end
  local ok, err = os.rename(tmp, path)
  if not ok then os.remove(tmp); error("could not write " .. path .. ": " .. tostring(err)) end
end

local function read_mrpack(path)
  local ok, entries = pcall(lib.zip_read, path)
  if not ok then error("invalid server archive " .. path .. ": " .. tostring(entries)) end
  local archive = {}
  local names = {}
  for _, entry in ipairs(entries) do
    if entry.name:sub(-1) ~= "/" then
      if archive[entry.name] then error("duplicate entries in " .. path) end
      archive[entry.name] = entry.data
      names[#names + 1] = entry.name
    end
  end
  local index_data = archive["modrinth.index.json"]
  if not index_data then error("invalid modrinth.index.json in " .. path .. ": missing") end
  local ok_index, index = pcall(json_decode, index_data)
  if not ok_index or type(index) ~= "table" then
    error("invalid modrinth.index.json in " .. path)
  end
  local overrides = {}
  for _, name in ipairs(names) do
    if name ~= "modrinth.index.json" then
      if name:sub(1, #"overrides/") ~= "overrides/" then
        error("unexpected archive entry: " .. name)
      end
      overrides[name:sub(#"overrides/" + 1)] = archive[name]
    end
  end
  return index, overrides
end

local function write_overrides(staged, overrides)
  local generated = {}
  for _, name in ipairs(GENERATED_FILES) do generated[lower(name)] = true end
  for _, name in ipairs(sorted_keys(overrides)) do
    safe_name(name)
    if generated[lower(name)] then error("override would overwrite generated file: " .. name) end
    local target = staged .. "/" .. name
    if lib.exists(target) then error("override would overwrite existing file: " .. name) end
    lib.mkdir_p(lib.dirname(target))
    local ok, err = lib.write_file(target, overrides[name])
    if not ok then error("override write failed: " .. tostring(err)) end
  end
end

local function build_server_zip(args)
  local source = args.source
  local output = args.output
  if not lib.exists(source) then error("server archive not found: " .. tostring(source)) end
  local index, overrides = read_mrpack(source)
  local deps = index.dependencies or {}
  if deps.neoforge ~= NEOFORGE_VERSION then
    error(string.format("archive targets NeoForge %s, this builder installs %s",
      tostring(deps.neoforge), NEOFORGE_VERSION))
  end
  local server_files = {}
  for _, entry in ipairs(index.files or {}) do
    if entry.env and entry.env.server ~= "unsupported" then
      server_files[#server_files + 1] = entry
    end
  end
  if #server_files == 0 then error("archive contains no server-side mods") end
  local java = args.java
  local version_out = lib.run_capture(shell_quote(java) .. " -version 2>&1")
  if not version_out:find('version "21.', 1, true) then
    error("expected Java 21, found: " .. trim(version_out):sub(1, 80))
  end
  local temp = trim(lib.run_capture("mktemp -d -t minea-server-XXXXXX"))
  if temp == "" then error("cannot create temp directory") end
  local function cleanup() lib.remove_tree(temp) end
  local ok, err = pcall(function()
    local staged = temp .. "/server"
    local cache = temp .. "/cache"
    lib.mkdir_p(staged)
    lib.mkdir_p(cache)
    local installer = temp .. "/neoforge-installer.jar"
    fetch(INSTALLER_URL, installer, "sha256", INSTALLER_SHA256)
    local install = lib.run_status(shell_quote(java) .. " -jar " .. shell_quote(installer)
      .. " --installServer " .. shell_quote(staged))
    if install ~= 0 then error("NeoForge installer failed") end
    for _, entry in ipairs(server_files) do
      local name = safe_name(entry.path)
      local target = staged .. "/" .. name
      if lib.exists(target) then error("mod already provided by the installer: " .. name) end
      lib.mkdir_p(lib.dirname(target))
      local cached = cache .. "/" .. name:gsub("/", "_")
      fetch(download_url(entry), cached, "sha512", entry.hashes.sha512)
      local size = tonumber((lib.run_capture("stat -c %s -- " .. shell_quote(cached)):gsub("%s+", "")))
      if size ~= entry.fileSize then error("size mismatch for " .. name) end
      local mv = lib.run_status("mv -f -- " .. shell_quote(cached) .. " " .. shell_quote(target))
      if mv ~= 0 then error("could not stage " .. name) end
    end
    write_overrides(staged, overrides)
    lib.write_file(staged .. "/server.properties", SERVER_PROPERTIES)
    lib.write_file(staged .. "/user_jvm_args.txt", USER_JVM_ARGS)
    lib.write_file(staged .. "/start.sh", START_SH)
    lib.write_file(staged .. "/start.bat", START_BAT)
    lib.run_status("chmod 755 -- " .. shell_quote(staged .. "/start.sh"))
    local entries = {}
    for _, name in ipairs(lib.list_files(staged)) do
      if not EXCLUDED_FILES[name] then
        local excluded = false
        for _, prefix in ipairs(EXCLUDED_PREFIXES) do
          if name:sub(1, #prefix) == prefix then excluded = true break end
        end
        if not excluded and name ~= ("neoforge-" .. NEOFORGE_VERSION .. "-installer.jar") then
          if not lib.exists(staged .. "/" .. name) then error("symlink not allowed: " .. name) end
          local data = lib.read_file(staged .. "/" .. name)
          entries[#entries + 1] = {
            name = name, data = data, method = 8,
            external_attr = (name:sub(-2) == ".sh" and 33261 or 33188) * 65536,
            create_system = 3,
          }
        end
      end
    end
    table.sort(entries, function(a, b) return a.name < b.name end)
    local has_neoforge = false
    for _, e in ipairs(entries) do
      if e.name:sub(1, #"libraries/net/neoforged/neoforge/") ==
          "libraries/net/neoforged/neoforge/" then has_neoforge = true break end
    end
    if not has_neoforge then error("installer did not produce NeoForge launch libraries") end
    lib.mkdir_p(lib.dirname(output))
    local tmp = temp .. "/server.zip"
    lib.zip_write(tmp, entries, { method = 8, date_time = { 1980, 1, 1, 0, 0, 0 } })
    local cp = lib.run_status("cp -f -- " .. shell_quote(tmp) .. " " .. shell_quote(output))
    if cp ~= 0 then error("could not write " .. output) end
    local mods = 0
    for _, e in ipairs(entries) do
      if e.name:sub(1, #"mods/") == "mods/" and e.name:sub(-4) == ".jar" then mods = mods + 1 end
    end
    local size = lib.run_capture("stat -c %s -- " .. shell_quote(output)):gsub("%s+", "")
    printf("%s: %d server mods, %d entries, %.1f MB\n", output, mods, #entries, tonumber(size) / 1e6)
  end)
  cleanup()
  if not ok then error(err) end
end

local function build_server_zip_cli(argv)
  local opts = lib.parse_args(argv, {
    flags = {
      ["--source"] = { key = "source", kind = "value" },
      ["--output"] = { key = "output", kind = "value" },
      ["--java"] = { key = "java", kind = "value",
        default = "/usr/lib/jvm/java-21-openjdk-amd64/bin/java" },
    },
    positionals = {},
  })
  if not opts.source or not opts.output then error("missing --source/--output") end
  local ok, err = pcall(build_server_zip, opts)
  if not ok then eprintf("Build failed: %s\n", tostring(err)); return 1 end
  return 0
end

M.safe = safe_name
M.download_url = download_url
M.write_overrides = write_overrides
M.fetch = fetch
M.GENERATED_FILES = GENERATED_FILES
M.build_server_zip = build_server_zip

-- ================================================================ perf-gate

local SCHEMA_VERSION = 1
local ANSI_RE = "\27%[[0-9;]*m"
local TIMESTAMP_PATTERN = "^%[([%d]+%a%a%a%d%d%d%d %d%d:%d%d:%d%d%.?%d*)%]"
local MONTHS = { Jan = 1, Feb = 2, Mar = 3, Apr = 4, May = 5, Jun = 6,
  Jul = 7, Aug = 8, Sep = 9, Oct = 10, Nov = 11, Dec = 12 }

local function parse_timestamp(line)
  local value = line:match(TIMESTAMP_PATTERN)
  if not value then return nil end
  -- Lua patterns cannot mix captures across month; parse explicitly.
  local day = tonumber(value:match("^(%d+)"))
  local mname = value:sub(#tostring(day) + 1, #tostring(day) + 3)
  mon = MONTHS[mname]
  year = tonumber(value:sub(#tostring(day) + 4, #tostring(day) + 7))
  local rest = value:sub(#tostring(day) + 9)
  hour = tonumber(rest:match("^(%d%d)"))
  minute = tonumber(rest:match("^%d%d:(%d%d)"))
  local sec_str = rest:match("^%d%d:%d%d:(%d%d%.?%d*)")
  if not (day and mon and year and hour and minute and sec_str) then return nil end
  local sec = tonumber(sec_str:match("^(%d+)"))
  local frac = tonumber(sec_str:match("%.(%d+)") or "0") / (10 ^ #(sec_str:match("%.(%d+)") or ""))
  if not sec_str:find(".", 1, true) then frac = 0 end
  local epoch = os.time({ year = year, month = mon, day = day, hour = hour, min = minute, sec = sec })
  if not epoch then return nil end
  return epoch + frac
end

local function elapsed(origin, current)
  if origin == nil or current == nil then return nil end
  return tonumber(string.format("%.3f", current - origin))
end

local function unique_warnings(items)
  local seen, ordered = {}, {}
  for _, item in ipairs(items) do
    if not seen[item] then seen[item] = true; ordered[#ordered + 1] = item end
  end
  return ordered
end

local function analyze_lines(lines, kind)
  local swiftboot_warnings = {}
  local mixin_errors = 0
  local audit_report_written = false
  local blacklist_lines = 0
  local field_errors = 0
  local record_failures = 0
  local boot_done_seconds = nil
  local modernfix_server_seconds = nil
  local datapack_loads = {}
  local clean_stop = false
  local done_to_saved_seconds = nil
  local modernfix_game_seconds = nil
  local modernfix_baking_minutes = nil
  local all_resources_loaded = false
  local all_resources_loaded_elapsed = nil
  local swiftboot_menu_elapsed = nil
  local missing_model_warnings = 0
  local blockstate_exception_lines = 0
  local origin, done_at, saved_at = nil, nil, nil
  local stopping, saved = false, false
  for _, raw in ipairs(lines) do
    local line = raw:gsub(ANSI_RE, ""):gsub("\r$", "")
    local now = parse_timestamp(line)
    if origin == nil and now ~= nil then origin = now end
    if line:find("Skipped a patch of", 1, true) or line:find("Could not patch", 1, true) then
      swiftboot_warnings[#swiftboot_warnings + 1] = trim((line:gsub("^%[[^%]]+%]", "")))
    end
    if line:find("InjectionError", 1, true) or line:find("Mixin apply failed", 1, true)
        or line:find("MixinTransformerError", 1, true)
        or line:find("Critical injection failure", 1, true) then
      mixin_errors = mixin_errors + 1
    end
    if line:find("Failed to get field MixinConfig.", 1, true) then field_errors = field_errors + 1 end
    if line:find("Failed to record config:", 1, true) then record_failures = record_failures + 1 end
    if line:find("Blacklisted mixin:", 1, true)
        or (line:find("Blacklisted ", 1, true) and line:find("mixin(s)", 1, true)) then
      blacklist_lines = blacklist_lines + 1
    end
    if line:find("Audit report written", 1, true) then audit_report_written = true end
    if kind == "server" then
      if boot_done_seconds == nil then
        local value = line:match("Done %(([%d%.]+)s%)!")
        if value then boot_done_seconds = tonumber(value); done_at = now end
      end
      local v = line:match("Dedicated server took ([%d%.]+) seconds")
      if v then modernfix_server_seconds = tonumber(v) end
      v = line:match("Initial datapack load took ([%d%.]+) s")
      if v then datapack_loads[#datapack_loads + 1] = tonumber(v) end
      if line:find("Stopping server", 1, true) then stopping = true end
      if line:find("All chunks are saved", 1, true)
          or line:find("All dimensions are saved", 1, true) then
        saved = true; saved_at = now
      end
    else
      if modernfix_game_seconds == nil then
        local v = line:match("Game took ([%d%.]+) seconds")
        if v then modernfix_game_seconds = tonumber(v) end
      end
      local v = line:match("Posting dynamic ModelEvent%.ModifyBakingResult to mods took ([%d%.]+) min")
      if v then modernfix_baking_minutes = tonumber(v) end
      if line:find("All resources loaded", 1, true) then
        if not all_resources_loaded then all_resources_loaded_elapsed = elapsed(origin, now) end
        all_resources_loaded = true
      end
      if lower(line):find("swiftboot", 1, true) and lower(line):find("menu", 1, true) then
        if swiftboot_menu_elapsed == nil then swiftboot_menu_elapsed = elapsed(origin, now) end
      end
      if line:find("missing model for variant", 1, true) then
        missing_model_warnings = missing_model_warnings + 1
      end
      if line:find("Exception loading blockstate definition", 1, true) then
        blockstate_exception_lines = blockstate_exception_lines + 1
      end
    end
  end
  local report = {
    log_lines = #lines,
    swiftboot_warning_count = #swiftboot_warnings,
    swiftboot_warnings = lib.json_array(unique_warnings(swiftboot_warnings)),
    mixin_errors = mixin_errors,
    mixinhelper_audit_report_written = audit_report_written,
    mixinhelper_blacklisted_mixin_lines = blacklist_lines,
    mixinhelper_field_errors = field_errors,
    mixinhelper_record_failures = record_failures,
  }
  if kind == "server" then
    clean_stop = stopping and saved
    if clean_stop then done_to_saved_seconds = elapsed(done_at, saved_at) end
    report.boot_done_seconds = boot_done_seconds
    report.modernfix_server_seconds = modernfix_server_seconds
    report.initial_datapack_load_seconds = lib.json_array(datapack_loads)
    report.clean_stop = clean_stop
    report.done_to_saved_seconds = done_to_saved_seconds
  else
    report.modernfix_game_seconds = modernfix_game_seconds
    report.modernfix_modify_baking_minutes = modernfix_baking_minutes
    report.all_resources_loaded = all_resources_loaded
    report.all_resources_loaded_elapsed_seconds = all_resources_loaded_elapsed
    report.swiftboot_menu_elapsed_seconds = swiftboot_menu_elapsed
    report.missing_model_warnings = missing_model_warnings
    report.blockstate_exception_lines = blockstate_exception_lines
  end
  return report
end

local function analyze_log(path, kind)
  local data, err = lib.read_file(path)
  if not data then error(err or ("cannot read " .. path)) end
  local report = analyze_lines(lib.split_lines(data), kind)
  report.log_bytes = #data
  return report
end

local function build_receipt(client_log, server_log, meta)
  local meta_dict = {}
  for _, item in ipairs(meta or {}) do
    local key, value = item:match("^([^=]+)=(.*)$")
    if not key then error("meta must be KEY=VALUE: " .. string.format("%q", item)) end
    meta_dict[key] = value
  end
  local receipt = {
    schema_version = SCHEMA_VERSION,
    meta = object(meta_dict),
    client = client_log and analyze_log(client_log, "client") or nil,
    server = server_log and analyze_log(server_log, "server") or nil,
  }
  local issues = lib.json_array({})
  for _, side in ipairs({ "client", "server" }) do
    local report = receipt[side]
    if report then
      if report.mixin_errors ~= 0 then
        issues[#issues + 1] = side .. ": " .. report.mixin_errors .. " mixin failure line(s)"
      end
      if report.swiftboot_warning_count ~= 0 then
        issues[#issues + 1] = side .. ": " .. report.swiftboot_warning_count
          .. " SwiftBoot patch warning(s)"
      end
    end
  end
  return receipt, issues
end

local function perf_gate_cli(argv)
  local opts = lib.parse_args(argv, {
    flags = {
      ["--client-log"] = { key = "client_log", kind = "value" },
      ["--server-log"] = { key = "server_log", kind = "value" },
      ["--meta"] = { key = "meta", kind = "multi" },
      ["--output"] = { key = "output", kind = "value" },
      ["--fail-on-issues"] = { key = "fail_on_issues", kind = "bool" },
      ["--max-server-done-seconds"] = { key = "max_server_done", kind = "value" },
      ["--max-client-game-seconds"] = { key = "max_client_game", kind = "value" },
    },
    positionals = {},
  })
  if not opts.client_log and not opts.server_log then
    eprintf("usage: perf-gate.lua --client-log PATH or --server-log PATH\n")
    return 2
  end
  local ok, receipt, issues = pcall(build_receipt, opts.client_log, opts.server_log, opts.meta)
  if not ok then eprintf("perf-gate: %s\n", tostring(receipt)); return 2 end
  if opts.max_server_done ~= nil then
    local value = receipt.server and receipt.server.boot_done_seconds or nil
    if value == nil then
      issues[#issues + 1] = "server: boot Done timing missing"
    elseif value > tonumber(opts.max_server_done) then
      issues[#issues + 1] = string.format("server: Done %ss exceeds budget %ss",
        tostring(value), opts.max_server_done)
    end
  end
  if opts.max_client_game ~= nil then
    local value = receipt.client and receipt.client.modernfix_game_seconds or nil
    if value == nil then
      issues[#issues + 1] = "client: modernfix Game took timing missing"
    elseif value > tonumber(opts.max_client_game) then
      issues[#issues + 1] = string.format("client: Game took %ss exceeds budget %ss",
        tostring(value), opts.max_client_game)
    end
  end
  receipt.issues = issues
  local output = json_encode(receipt, { indent = 2, sort_keys = true }) .. "\n"
  if opts.output then
    lib.write_file(opts.output, output)
  else
    io.write(output)
  end
  if opts.fail_on_issues and #issues > 0 then
    for _, issue in ipairs(issues) do eprintf("perf-gate: %s\n", issue) end
    return 1
  end
  return 0
end

M.analyze_lines = analyze_lines
M.analyze_log = analyze_log
M.build_receipt = build_receipt

-- ============================================================ audit tools

local MODRINTH_API = "https://api.modrinth.com/v2/project/%s/version"
local MODRINTH_UA = "Mineaeronatics-version-audit/1.0"

local function audit_newest_for_target(versions, exact, fallback, loader)
  exact = exact or "1.21.1"
  fallback = fallback or "1.21"
  loader = loader or "neoforge"
  local function matching(accepted)
    local matches = {}
    for _, version in ipairs(versions) do
      local game_ok, loader_ok = false, false
      for _, game in ipairs(version.game_versions or {}) do
        for _, want in ipairs(accepted) do if game == want then game_ok = true end end
      end
      for _, l in ipairs(version.loaders or {}) do if l == loader then loader_ok = true end end
      if game_ok and loader_ok then matches[#matches + 1] = version end
    end
    return matches
  end
  for _, accepted in ipairs({ { exact }, { fallback } }) do
    local candidates = matching(accepted)
    local releases = {}
    for _, version in ipairs(candidates) do
      if version.version_type == "release" then releases[#releases + 1] = version end
    end
    local pool = #releases > 0 and releases or candidates
    if #pool > 0 then
      local best = pool[1]
      for _, version in ipairs(pool) do
        if (version.date_published or "") > (best.date_published or "") then best = version end
      end
      return best
    end
  end
  return nil
end

local function audit_fetch(project_id, timeout, cache)
  timeout = timeout or 30
  cache = cache or {}
  if cache[project_id] ~= nil then return cache[project_id] end
  local url = string.format(MODRINTH_API, project_id)
  local out = lib.run_capture("curl -fsSL --max-time " .. tostring(timeout)
    .. " -A " .. shell_quote(MODRINTH_UA) .. " -- " .. shell_quote(url))
  if out == "" then error("request failed for " .. project_id) end
  local ok, data = pcall(json_decode, out)
  if not ok then error("invalid JSON for " .. project_id) end
  cache[project_id] = data
  return data
end

local function audit_report(rows)
  printf("%s\n", json_encode(rows, { indent = 1, sort_keys = true }))
  for _, row in ipairs(rows) do
    if row.status == "behind" then return 1 end
  end
  return 0
end

local function audit_inventory(source)
  source = source or (ROOT .. "/pakku/full-source")
  local ok1, manifest = pcall(read_json, source .. "/pakku.json")
  local ok2, lock = pcall(read_json, source .. "/pakku-lock.json")
  local ok3, policy = pcall(read_json, source .. "/export-pins.json")
  if not (ok1 and ok2 and ok3) then error("invalid Pakku audit inputs in " .. source) end
  local rows = {}
  local sides = { CLIENT = true, SERVER = true, BOTH = true }
  local locked_slugs = {}
  for _, project in ipairs(lock.projects or {}) do
    local files = project.files
    if type(files) ~= "table" or #files ~= 1 then
      error("unsupported native audit source: " .. tostring(files))
    end
    local file = files[1]
    if file.type ~= "modrinth" then
      error("unsupported native audit source: " .. tostring(file.type))
    end
    local slug = project.slug and project.slug.modrinth
    local side = project.side
    local url = file.url
    if type(url) ~= "string" or url:sub(1, #"https://") ~= "https://"
        or url:find("%", 1, true) then
      error("invalid percent-encoded Modrinth URL for " .. tostring(slug) .. ": "
        .. tostring(url))
    end
    if locked_slugs[slug] or not sides[side] then
      error("invalid or duplicate locked project: " .. tostring(slug) .. " (" .. tostring(side) .. ")")
    end
    locked_slugs[slug] = true
    local loader = project.type == "SHADER" and "iris" or "neoforge"
    rows[#rows + 1] = {
      filename = file.file_name, name = slug, project = file.parent_id,
      pinned = file.id, loader = loader,
    }
  end
  local manifest_sides = {}
  for slug, project in pairs(manifest.projects or {}) do
    manifest_sides[slug] = project.side
  end
  local manifest_keys = sorted_keys(manifest_sides)
  local locked_keys = sorted_keys(locked_slugs)
  if #manifest_keys ~= #locked_keys then error("Pakku manifest and lock disagree on project membership") end
  for i, key in ipairs(manifest_keys) do
    if key ~= locked_keys[i] then error("Pakku manifest and lock disagree on project membership") end
  end
  local invalid = {}
  for _, slug in ipairs(manifest_keys) do
    if not sides[manifest_sides[slug]] then invalid[#invalid + 1] = slug end
  end
  if #invalid > 0 then
    table.sort(invalid)
    error("invalid configured sides for: " .. table.concat(invalid, ", "))
  end
  for _, pin in ipairs(policy.external_refs or {}) do
    rows[#rows + 1] = { filename = pin.path, name = pin.path, status = "not-modrinth" }
  end
  for path, _ in pairs(policy.embedded or {}) do
    rows[#rows + 1] = { filename = path, name = path, status = "not-modrinth" }
  end
  table.sort(rows, function(a, b) return a.filename < b.filename end)
  return rows
end

local function audit_pakku_cli(argv)
  local opts = lib.parse_args(argv, {
    flags = {
      ["--source"] = { key = "source", kind = "value" },
      ["--inventory"] = { key = "inventory", kind = "bool" },
    },
    positionals = {},
  })
  local ok, rows = pcall(audit_inventory, opts.source)
  if not ok then eprintf("audit-pakku: %s\n", tostring(rows)); return 1 end
  if opts.inventory then
    io.write(json_encode(rows, { indent = 2 }) .. "\n")
    return 0
  end
  local cache = {}
  for _, row in ipairs(rows) do
    if row.project then
      local fetched, versions = pcall(audit_fetch, row.project, 30, cache)
      if not fetched then
        row.status = "error"; row.detail = tostring(versions)
      else
        local latest = audit_newest_for_target(versions, nil, nil, row.loader)
        if latest == nil then
          row.status = "no-target-version"
        else
          row.status = latest.id == row.pinned and "current" or "behind"
          row.latest = latest.version_number
          row.latest_id = latest.id
        end
      end
    end
  end
  local result = audit_report(rows)
  for _, row in ipairs(rows) do if row.status == "error" then return 2 end end
  return result
end

M.newest_for_target = audit_newest_for_target
M.report = audit_report
M.fetch = audit_fetch
M.inventory = audit_inventory

-- ==================================================================== check

local function run_checks(checks, root)
  for _, check in ipairs(checks) do
    printf("== %s ==\n", check.label)
    local command = "cd " .. shell_quote(root) .. " && " .. check.command
    if check.quiet then command = command .. " >/dev/null" end
    local code = lib.run_status(command)
    if code ~= 0 then
      eprintf("FENCE refused: %s exited %d\n", check.label, code)
      return code
    end
  end
  return 0
end

local function check_self_test()
  local temp = trim(lib.run_capture("mktemp -d -t fence-XXXXXX"))
  if temp == "" then eprintf("SELF-TEST failed: cannot create temp dir\n"); return 1 end
  local checks = {
    { label = "deliberate failure", command = "exit 7" },
    { label = "must not run", command = "touch ran" },
  }
  local code = run_checks(checks, temp)
  local ran = lib.exists(temp .. "/ran")
  lib.remove_tree(temp)
  if code ~= 7 or ran then
    eprintf("SELF-TEST failed: a failing check was accepted or later checks ran\n")
    return 1
  end
  printf("SELF-TEST passed: failing check refused (exit 7), later checks skipped\n")
  return 0
end

local function check_cli(argv)
  local opts = lib.parse_args(argv, {
    flags = { ["--self-test"] = { key = "self_test", kind = "bool" } },
    positionals = {},
  })
  if opts.self_test then return check_self_test() end
  local luajit = os.getenv("LUAJIT_BIN") or "luajit"
  local checks = {
    { label = "lua syntax", command = "for f in tools/packlib.lua tools/packtools.lua tests/run.lua; "
      .. "do " .. shell_quote(luajit) .. " -bl \"$f\" >/dev/null || exit 1; done" },
    { label = "export pins and checksums",
      command = shell_quote(luajit) .. " tools/packtools.lua validate-pack" },
    { label = "pakku metadata",
      command = shell_quote(luajit) .. " tools/packtools.lua audit-pakku --inventory", quiet = true },
    { label = "unit tests", command = shell_quote(luajit) .. " tests/run.lua" },
  }
  return run_checks(checks, ROOT)
end

M.run_checks = run_checks
M.self_test = check_self_test

-- =========================================================== magiclib tools

local function magiclib_repack(source, output)
  local here = ROOT .. "/vendor/magiclib"
  local source_sha512 = "ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3"
  local source_size = 1752639
  local output_sha256 = "c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002"
  local output_sha512 = "a6fba0e6e71984e7a405155c9dcd5581b66af7c7e82590f3dfa26ecdccddb05f54d665a1184f2b65c3528dda1e89e3fb1395c09f9dc78e882c22004a091e841f"
  local output_size = 1730664
  local remove = {
    ["magiclib-malilib-extra.mixins.json"] = true,
    ["top/hendrixshen/magiclib/entrypoint/malilib/"] = true,
    ["top/hendrixshen/magiclib/entrypoint/malilib/MagicLibNeoForge.class"] = true,
  }
  local replace = {
    ["META-INF/MANIFEST.MF"] = here .. "/metadata/META-INF/MANIFEST.MF",
    ["META-INF/mods.toml"] = here .. "/metadata/META-INF/mods.toml",
    ["META-INF/neoforge.mods.toml"] = here .. "/metadata/META-INF/neoforge.mods.toml",
  }
  local source_data = lib.read_file(source)
  if not source_data then eprintf("cannot read %s\n", source); return 1 end
  if #source_data ~= source_size or sha512(source_data) ~= source_sha512 then
    eprintf("source JAR is not the pinned publisher t8Km6ejk file\n"); return 1
  end
  if lib.exists(output) then eprintf("refusing to overwrite %s\n", output); return 1 end
  local entries = lib.zip_read(source)
  local names = {}
  for _, entry in ipairs(entries) do names[entry.name] = true end
  local missing = {}
  for name, _ in pairs(replace) do if not names[name] then missing[#missing + 1] = name end end
  for name, _ in pairs(remove) do if not names[name] then missing[#missing + 1] = name end end
  if #missing > 0 then
    table.sort(missing)
    eprintf("source JAR lacks expected entries: %s\n", table.concat(missing, ", "))
    return 1
  end
  local out_entries = {}
  for _, entry in ipairs(entries) do
    if not remove[entry.name] then
      local data = entry.data
      if replace[entry.name] then data = lib.read_file(replace[entry.name]) end
      out_entries[#out_entries + 1] = {
        name = entry.name, data = data, method = entry.method, time = entry.time,
        date = entry.date, external_attr = entry.external_attr,
        create_system = entry.create_system or 0, flag_bits = entry.flag_bits,
        extra = entry.extra, comment = entry.comment,
      }
    end
  end
  lib.zip_write(output, out_entries, {})
  local result = lib.read_file(output)
  if #result ~= output_size or sha256(result) ~= output_sha256
      or sha512(result) ~= output_sha512 then
    eprintf("repacked JAR does not match the pinned output hashes\n"); return 1
  end
  printf("repacked %d bytes sha256 %s sha512 %s\n", #result, sha256(result), sha512(result))
  return 0
end

local function magiclib_source_bundle(output, archive_path)
  local here = ROOT .. "/vendor/magiclib"
  local commit = "e3415015670294479745f7ae9cc319ba4ddefe2a"
  local archive_url = "https://github.com/Hendrix-Shen/MagicLib/archive/" .. commit .. ".tar.gz"
  local archive_sha256 = "4405ab75645e0713c32372ed8a0524c74e97725aac3b50772a097475d817b5c9"
  if lib.exists(output) then eprintf("refusing to overwrite %s\n", output); return 1 end
  local archive
  if archive_path then
    archive = lib.read_file(archive_path)
  else
    local tmp = trim(lib.run_capture("mktemp -t magiclib-src-XXXXXX"))
    local code = lib.run_status("curl -fsSL --max-time 120 -A "
      .. shell_quote("mineaeronatics-magiclib-source/1.0") .. " -o " .. shell_quote(tmp)
      .. " -- " .. shell_quote(archive_url))
    if code == 0 then archive = lib.read_file(tmp) end
    os.remove(tmp)
  end
  if not archive then eprintf("download failed\n"); return 1 end
  if sha256(archive) ~= archive_sha256 then
    eprintf("upstream source archive hash mismatch\n"); return 1
  end
  local temp = trim(lib.run_capture("mktemp -d -t magiclib-tree-XXXXXX"))
  local archive_file = temp .. "/archive.tar.gz"
  lib.write_file(archive_file, archive)
  local tree = temp .. "/tree"
  lib.mkdir_p(tree)
  local code = lib.run_status("tar -xzf " .. shell_quote(archive_file) .. " -C " .. shell_quote(tree))
  if code ~= 0 then lib.remove_tree(temp); eprintf("cannot extract archive\n"); return 1 end
  local entries = {}
  for _, rel in ipairs(lib.list_files(tree)) do
    local slash = rel:find("/", 1, true)
    if slash then
      entries[#entries + 1] = { name = "upstream/" .. rel:sub(slash + 1),
        data = lib.read_file(tree .. "/" .. rel) }
    end
  end
  table.sort(entries, function(a, b) return a.name < b.name end)
  local local_entries = {
    { "local/packtools.lua", script_dir .. "/packtools.lua" },
    { "local/packlib.lua", script_dir .. "/packlib.lua" },
    { "local/README.md", here .. "/README.md" },
    { "local/metadata/META-INF/MANIFEST.MF", here .. "/metadata/META-INF/MANIFEST.MF" },
    { "local/metadata/META-INF/mods.toml", here .. "/metadata/META-INF/mods.toml" },
    { "local/metadata/META-INF/neoforge.mods.toml", here .. "/metadata/META-INF/neoforge.mods.toml" },
    { "licenses/MagicLib-LGPL-3.0.txt", ROOT .. "/licenses/MagicLib-LGPL-3.0.txt" },
    { "licenses/MixinExtras-MIT.txt", ROOT .. "/licenses/MixinExtras-MIT.txt" },
    { "licenses/MagicLib-CORRESPONDING-SOURCE.md", ROOT .. "/licenses/MagicLib-CORRESPONDING-SOURCE.md" },
  }
  for _, item in ipairs(local_entries) do
    entries[#entries + 1] = { name = item[1], data = lib.read_file(item[2]) }
  end
  local manifest = "MagicLib 0.8.882 (MC 1.21.1 NeoForge) corresponding source\n"
    .. "Upstream source: https://github.com/Hendrix-Shen/MagicLib/tree/" .. commit .. "\n"
    .. "Upstream archive: " .. archive_url .. "\n"
    .. "Upstream archive SHA-256: " .. archive_sha256 .. "\n"
    .. "Pinned publisher JAR (Modrinth t8Km6ejk): "
    .. "ef38b9a682b6ce65b399d78277410ec74f63a7860ae074cb0957cabcb883a0bb7592556eb0dae8ba5a1bf66a14578240bcfac53d6012c29938a43dff528cfda3\n"
    .. "Local repack output JAR SHA-256: "
    .. "c5412ed7f0d5e918455359aa250cee4978db14024030997ad3a96b00214ca002\n"
    .. "Local modification: remove magiclib-malilib-extra.mixins.json, "
    .. "top/hendrixshen/magiclib/entrypoint/malilib/ and its MagicLibNeoForge.class; "
    .. "replace META-INF/MANIFEST.MF, META-INF/mods.toml and META-INF/neoforge.mods.toml "
    .. "as tracked under local/metadata/.\n"
  entries[#entries + 1] = { name = "SOURCE-MANIFEST.txt", data = manifest }
  for _, entry in ipairs(entries) do
    entry.method = 8
    entry.date_time = { 1980, 2, 1, 0, 0, 0 }
    entry.external_attr = 33188 * 65536
    entry.create_system = 3
  end
  lib.zip_write(output, entries, { method = 8, date_time = { 1980, 2, 1, 0, 0, 0 } })
  local result = lib.read_file(output)
  lib.remove_tree(temp)
  printf("source bundle %d bytes entries %d sha256 %s\n", #result, #entries, sha256(result))
  return 0
end

local function magiclib_repack_cli(argv)
  local opts = lib.parse_args(argv, { positionals = { "source", "output" } })
  local ok, code = pcall(magiclib_repack, opts.source, opts.output)
  if not ok then eprintf("packtools: %s\n", tostring(code)); return 1 end
  return code
end

local function magiclib_source_cli(argv)
  local opts = lib.parse_args(argv, {
    flags = { ["--archive"] = { key = "archive", kind = "value" } },
    positionals = { "output" },
  })
  local ok, code = pcall(magiclib_source_bundle, opts.output, opts.archive)
  if not ok then eprintf("packtools: %s\n", tostring(code)); return 1 end
  return code
end

M.magiclib_repack = magiclib_repack
M.magiclib_source_bundle = magiclib_source_bundle

-- ===================================================================== main

local COMMANDS = {
  ["validate-pack"] = validate_pack_cli,
  ["audit-pakku"] = audit_pakku_cli,
  ["build-server-zip"] = build_server_zip_cli,
  ["perf-gate"] = perf_gate_cli,
  ["stage-public-inputs"] = stage_cli,
  ["project-exports"] = project_cli,
  ["magiclib-repack"] = magiclib_repack_cli,
  ["magiclib-source-bundle"] = magiclib_source_cli,
  ["check"] = check_cli,
}

local USAGE = [[usage: luajit tools/packtools.lua COMMAND [ARGS]
commands: validate-pack, audit-pakku, build-server-zip, perf-gate,
          stage-public-inputs, project-exports, magiclib-repack,
          magiclib-source-bundle, check
]]

function M.main(argv)
  if not argv or not argv[1] or argv[1] == "--help" or argv[1] == "-h" then
    io.write(USAGE)
    return argv and argv[1] and 0 or 2
  end
  local handler = COMMANDS[argv[1]]
  if not handler then
    eprintf("packtools: unknown command: %s\n%s", argv[1], USAGE)
    return 2
  end
  local rest = {}
  for i = 2, #argv do rest[#rest + 1] = argv[i] end
  local ok, code = xpcall(function() return handler(rest) end, function(err)
    return debug.traceback(tostring(err), 2)
  end)
  if not ok then
    eprintf("packtools: %s\n", tostring(code))
    return 2
  end
  return code or 0
end

if arg and arg[0] and arg[0]:match("packtools%.lua$") then
  os.exit(M.main(arg))
end



return M
