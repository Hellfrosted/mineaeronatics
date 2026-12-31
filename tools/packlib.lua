-- Shared LuaJIT helpers for Mineaeronatics pack tooling.
-- JSON, SHA-256/SHA-512, CRC32, raw zlib deflate/inflate and ZIP read/write
-- are provided without Python; zlib/libcrypto are loaded through LuaJIT FFI.

local ffi = require("ffi")

ffi.cdef[[
typedef struct evp_md_ctx_st EVP_MD_CTX;
typedef struct evp_md_st EVP_MD;
EVP_MD_CTX *EVP_MD_CTX_new(void);
void EVP_MD_CTX_free(EVP_MD_CTX *ctx);
const EVP_MD *EVP_sha256(void);
const EVP_MD *EVP_sha512(void);
int EVP_DigestInit_ex(EVP_MD_CTX *ctx, const EVP_MD *type, void *engine);
int EVP_DigestUpdate(EVP_MD_CTX *ctx, const void *d, size_t cnt);
int EVP_DigestFinal_ex(EVP_MD_CTX *ctx, unsigned char *md, unsigned int *s);

unsigned long crc32(unsigned long crc, const unsigned char *buf, unsigned int len);
typedef struct z_stream_s {
  const unsigned char *next_in;
  unsigned int avail_in;
  unsigned long total_in;
  unsigned char *next_out;
  unsigned int avail_out;
  unsigned long total_out;
  const char *msg;
  void *state;
  void *zalloc;
  void *zfree;
  void *opaque;
  int data_type;
  unsigned long adler;
  unsigned long reserved;
} z_stream;
const char *zlibVersion(void);
int deflateInit2_(z_stream *strm, int level, int method, int windowBits,
                  int memLevel, int strategy, const char *version, int stream_size);
int deflate(z_stream *strm, int flush);
int deflateEnd(z_stream *strm);
int inflateInit2_(z_stream *strm, int windowBits, const char *version,
                  int stream_size);
int inflate(z_stream *strm, int flush);
int inflateEnd(z_stream *strm);
]]

local crypto = ffi.load("crypto")
local zlib = ffi.load("libz.so.1")
local M = {}

-- ---------------------------------------------------------------- primitives

function M.shell_quote(value)
  return "'" .. tostring(value):gsub("'", "'\\''") .. "'"
end

function M.read_file(path)
  local fh, err = io.open(path, "rb")
  if not fh then return nil, err end
  local data = fh:read("*a")
  fh:close()
  return data
end

function M.write_file(path, data)
  local fh, err = io.open(path, "wb")
  if not fh then return nil, err end
  fh:write(data)
  fh:close()
  return true
end

function M.exists(path)
  local fh = io.open(path, "rb")
  if fh then fh:close() return true end
  return false
end

function M.is_dir(path)
  local ok = M.run_status("test -d " .. M.shell_quote(path))
  return ok == 0
end

function M.mkdir_p(path)
  if path == "" or path == "." then return true end
  local code = M.run_status("mkdir -p -- " .. M.shell_quote(path))
  if code ~= 0 then error("cannot create directory: " .. path) end
  return true
end

function M.remove_tree(path)
  M.run_status("rm -rf -- " .. M.shell_quote(path))
end

function M.run_status(command)
  local a, _, c = os.execute(command)
  if type(a) == "number" then
    if a >= 256 then return math.floor(a / 256) end
    return a
  end
  if a == true then return c or 0 end
  return c or 1
end

function M.run_capture(command)
  local handle = io.popen(command, "r")
  if not handle then return "" end
  local out = handle:read("*a")
  handle:close()
  return out
end

function M.realpath(path, must_exist)
  local flag = must_exist == false and "-m" or "-e"
  local out = M.run_capture("realpath " .. flag .. " -- " .. M.shell_quote(path) .. " 2>/dev/null")
  out = out:gsub("%s+$", "")
  if out == "" then return nil end
  return out
end

function M.dirname(path)
  return path:match("^(.*)/[^/]+$") or "."
end

function M.basename(path)
  return path:match("([^/]+)$") or path
end

function M.join(...)
  local parts = { ... }
  local result = table.concat(parts, "/")
  result = result:gsub("//+", "/")
  return result
end

function M.list_files(base)
  -- Sorted relative paths of all regular files below base.
  local out = M.run_capture("find " .. M.shell_quote(base) .. " -type f -print 2>/dev/null")
  local prefix = base:gsub("/+$", "") .. "/"
  local files = {}
  for line in out:gmatch("[^\n]+") do
    if line:sub(1, #prefix) == prefix then
      files[#files + 1] = line:sub(#prefix + 1)
    end
  end
  table.sort(files)
  return files
end

function M.copy_file(src, dst)
  local data, err = M.read_file(src)
  if not data then return nil, err end
  M.mkdir_p(M.dirname(dst))
  return M.write_file(dst, data)
end

function M.hex(data)
  return (data:gsub(".", function(ch)
    return string.format("%02x", ch:byte())
  end))
end

local function digest(kind, data)
  local ctx = crypto.EVP_MD_CTX_new()
  if ctx == nil then error("EVP_MD_CTX_new failed") end
  local md = kind == "sha512" and crypto.EVP_sha512() or crypto.EVP_sha256()
  if crypto.EVP_DigestInit_ex(ctx, md, nil) ~= 1 then
    crypto.EVP_MD_CTX_free(ctx); error("EVP_DigestInit_ex failed")
  end
  local ptr
  if #data > 0 then
    ptr = ffi.cast("const unsigned char *", data)
  else
    ptr = ffi.cast("const unsigned char *", ffi.new("uint8_t[1]"))
  end
  if crypto.EVP_DigestUpdate(ctx, ptr, #data) ~= 1 then
    crypto.EVP_MD_CTX_free(ctx); error("EVP_DigestUpdate failed")
  end
  local size = kind == "sha512" and 64 or 32
  local out = ffi.new("unsigned char[?]", size)
  local outlen = ffi.new("unsigned int[1]")
  if crypto.EVP_DigestFinal_ex(ctx, out, outlen) ~= 1 then
    crypto.EVP_MD_CTX_free(ctx); error("EVP_DigestFinal_ex failed")
  end
  crypto.EVP_MD_CTX_free(ctx)
  return M.hex(ffi.string(out, size))
end

function M.sha256(data) return digest("sha256", data) end
function M.sha512(data) return digest("sha512", data) end
function M.sha256_file(path)
  local data = M.read_file(path)
  if not data then return nil end
  return M.sha256(data)
end
function M.sha512_file(path)
  local data = M.read_file(path)
  if not data then return nil end
  return M.sha512(data)
end

function M.crc32(data)
  local ptr
  if #data > 0 then
    ptr = ffi.cast("const unsigned char *", data)
  else
    ptr = ffi.cast("const unsigned char *", ffi.new("uint8_t[1]"))
  end
  return tonumber(zlib.crc32(0, ptr, #data))
end

local function zinput(data)
  if #data > 0 then return ffi.cast("const unsigned char *", data) end
  return ffi.cast("const unsigned char *", ffi.new("uint8_t[1]"))
end

function M.deflate_raw(data, level)
  local strm = ffi.new("z_stream")
  local rc = zlib.deflateInit2_(strm, level or -1, 8, -15, 8, 0,
    zlib.zlibVersion(), ffi.sizeof(strm))
  if rc ~= 0 then error("deflateInit2 failed: " .. tostring(rc)) end
  local chunk = math.max(256, math.floor(#data / 4) + 64)
  local outbuf = ffi.new("unsigned char[?]", chunk)
  strm.next_in = zinput(data)
  strm.avail_in = #data
  local parts = {}
  while true do
    strm.next_out = outbuf
    strm.avail_out = chunk
    rc = zlib.deflate(strm, 4) -- Z_FINISH
    local produced = chunk - strm.avail_out
    if produced > 0 then parts[#parts + 1] = ffi.string(outbuf, produced) end
    if rc == 1 then break end
    if rc ~= 0 and rc ~= -5 then
      zlib.deflateEnd(strm)
      error("deflate failed: " .. tostring(rc))
    end
  end
  zlib.deflateEnd(strm)
  return table.concat(parts)
end

function M.inflate_raw(data)
  local strm = ffi.new("z_stream")
  local rc = zlib.inflateInit2_(strm, -15, zlib.zlibVersion(), ffi.sizeof(strm))
  if rc ~= 0 then error("inflateInit2 failed: " .. tostring(rc)) end
  local chunk = 16384
  local outbuf = ffi.new("unsigned char[?]", chunk)
  strm.next_in = zinput(data)
  strm.avail_in = #data
  local parts = {}
  while true do
    strm.next_out = outbuf
    strm.avail_out = chunk
    rc = zlib.inflate(strm, 0)
    local produced = chunk - strm.avail_out
    if produced > 0 then parts[#parts + 1] = ffi.string(outbuf, produced) end
    if rc == 1 then break end
    if rc ~= 0 then
      zlib.inflateEnd(strm)
      error("inflate failed: " .. tostring(rc))
    end
  end
  zlib.inflateEnd(strm)
  return table.concat(parts)
end

-- ---------------------------------------------------------------------- JSON

local JSON_ARRAY = { __json_array = true }
local JSON_OBJECT = { __json_object = true }
local JSON_NULL = setmetatable({}, { __tostring = function() return "null" end })

function M.json_array(t)
  return setmetatable(t or {}, JSON_ARRAY)
end

function M.is_array(value)
  return type(value) == "table" and getmetatable(value) == JSON_ARRAY
end

function M.is_object(value)
  return type(value) == "table" and getmetatable(value) == JSON_OBJECT
end

function M.json_object(t)
  return setmetatable(t or {}, JSON_OBJECT)
end

M.json_null = JSON_NULL

local function table_kind(value)
  local mt = getmetatable(value)
  if mt == JSON_ARRAY then return "array" end
  if mt == JSON_OBJECT then return "object" end
  local count = 0
  for key in pairs(value) do
    if type(key) ~= "number" then return "object" end
    count = count + 1
  end
  if count > 0 then return "array" end
  return "object"
end

local function utf8_encode(cp)
  if cp <= 0x7F then
    return string.char(cp)
  elseif cp <= 0x7FF then
    return string.char(0xC0 + math.floor(cp / 64), 0x80 + cp % 64)
  elseif cp <= 0xFFFF then
    return string.char(0xE0 + math.floor(cp / 4096),
      0x80 + math.floor(cp / 64) % 64, 0x80 + cp % 64)
  else
    return string.char(0xF0 + math.floor(cp / 262144),
      0x80 + math.floor(cp / 4096) % 64,
      0x80 + math.floor(cp / 64) % 64, 0x80 + cp % 64)
  end
end

local function utf8_codepoints(s)
  local out = {}
  local i = 1
  while i <= #s do
    local b = s:byte(i)
    local cp, len
    if b < 0x80 then cp, len = b, 1
    elseif b < 0xE0 then cp, len = b % 32, 2
    elseif b < 0xF0 then cp, len = b % 16, 3
    else cp, len = b % 8, 4 end
    if i + len - 1 > #s then cp, len = b, 1 end
    for j = 1, len - 1 do
      local nb = s:byte(i + j)
      if not nb or nb < 0x80 or nb > 0xBF then cp, len = b, 1; break end
      cp = cp * 64 + (nb % 64)
    end
    out[#out + 1] = cp
    i = i + len
  end
  return out
end

local function json_escape_string(s)
  local out = { '"' }
  for _, cp in ipairs(utf8_codepoints(s)) do
    if cp == 34 then out[#out + 1] = '\\"'
    elseif cp == 92 then out[#out + 1] = '\\\\'
    elseif cp == 8 then out[#out + 1] = '\\b'
    elseif cp == 12 then out[#out + 1] = '\\f'
    elseif cp == 10 then out[#out + 1] = '\\n'
    elseif cp == 13 then out[#out + 1] = '\\r'
    elseif cp == 9 then out[#out + 1] = '\\t'
    elseif cp < 32 then out[#out + 1] = string.format('\\u%04x', cp)
    elseif cp < 127 then out[#out + 1] = string.char(cp)
    elseif cp <= 0xFFFF then out[#out + 1] = string.format('\\u%04x', cp)
    else
      local v = cp - 0x10000
      out[#out + 1] = string.format('\\u%04x\\u%04x',
        0xD800 + math.floor(v / 1024), 0xDC00 + v % 1024)
    end
  end
  out[#out + 1] = '"'
  return table.concat(out)
end

local function json_encode_value(value, opts, level)
  local kind = type(value)
  if value == JSON_NULL or value == nil then return "null" end
  if kind == "boolean" then return value and "true" or "false" end
  if kind == "number" then
    if value ~= value or value == math.huge or value == -math.huge then
      return "null"
    end
    if value % 1 == 0 and math.abs(value) < 2 ^ 53 then
      return string.format("%d", value)
    end
    return tostring(value)
  end
  if kind == "string" then return json_escape_string(value) end
  if kind ~= "table" then error("cannot encode JSON value of type " .. kind) end
  local indent = opts and opts.indent
  local sort_keys = opts and opts.sort_keys
  local pad = indent and string.rep(" ", indent * level) or ""
  local child_pad = indent and string.rep(" ", indent * (level + 1)) or ""
  local tk = table_kind(value)
  if tk == "array" then
    local n = #value
    if n == 0 then return "[]" end
    local parts = {}
    for i = 1, n do
      parts[i] = json_encode_value(value[i], opts, level + 1)
    end
    if indent then
      return "[\n" .. child_pad .. table.concat(parts, ",\n" .. child_pad)
        .. "\n" .. pad .. "]"
    end
    return "[" .. table.concat(parts, ", ") .. "]"
  end
  local keys = {}
  for key in pairs(value) do
    if type(key) ~= "string" then error("JSON object keys must be strings") end
    keys[#keys + 1] = key
  end
  if sort_keys then table.sort(keys) end
  if #keys == 0 then return "{}" end
  local parts = {}
  for _, key in ipairs(keys) do
    local v = value[key]
    if v ~= JSON_NULL then
      local piece = json_escape_string(key) .. ": " .. json_encode_value(v, opts, level + 1)
      parts[#parts + 1] = piece
    end
  end
  if #parts == 0 then return "{}" end
  if indent then
    return "{\n" .. child_pad .. table.concat(parts, ",\n" .. child_pad)
      .. "\n" .. pad .. "}"
  end
  return "{" .. table.concat(parts, ", ") .. "}"
end

function M.json_encode(value, opts)
  opts = opts or {}
  return json_encode_value(value, opts, 0)
end

local function decode_error(text, pos, message)
  local line = 1
  for _ in text:sub(1, pos):gmatch("\n") do line = line + 1 end
  error(string.format("JSON decode error at line %d: %s", line, message))
end

local function json_decode(text)
  local pos = 1
  local len = #text
  local function skip()
    while pos <= len do
      local b = text:byte(pos)
      if b == 32 or b == 9 or b == 10 or b == 13 then pos = pos + 1
      else break end
    end
  end
  local parse_value
  local function parse_string()
    pos = pos + 1 -- opening quote
    local out = {}
    while pos <= len do
      local b = text:byte(pos)
      if b == 34 then pos = pos + 1 return table.concat(out) end
      if b == 92 then
        pos = pos + 1
        local esc = text:sub(pos, pos)
        if esc == '"' or esc == "\\" or esc == "/" then out[#out + 1] = esc; pos = pos + 1
        elseif esc == "b" then out[#out + 1] = "\b"; pos = pos + 1
        elseif esc == "f" then out[#out + 1] = "\f"; pos = pos + 1
        elseif esc == "n" then out[#out + 1] = "\n"; pos = pos + 1
        elseif esc == "r" then out[#out + 1] = "\r"; pos = pos + 1
        elseif esc == "t" then out[#out + 1] = "\t"; pos = pos + 1
        elseif esc == "u" then
          local hex = text:sub(pos + 1, pos + 4)
          if not hex:match("^%x%x%x%x$") then decode_error(text, pos, "bad unicode escape") end
          local cp = tonumber(hex, 16)
          pos = pos + 5
          if cp >= 0xD800 and cp <= 0xDBFF and text:sub(pos, pos + 1) == "\\u" then
            local low = tonumber(text:sub(pos + 2, pos + 5), 16)
            if low and low >= 0xDC00 and low <= 0xDFFF then
              cp = 0x10000 + (cp - 0xD800) * 1024 + (low - 0xDC00)
              pos = pos + 6
            end
          end
          out[#out + 1] = utf8_encode(cp)
        else
          decode_error(text, pos, "bad escape sequence")
        end
      else
        if b < 32 then decode_error(text, pos, "control character in string") end
        out[#out + 1] = text:sub(pos, pos)
        pos = pos + 1
      end
    end
    decode_error(text, pos, "unterminated string")
  end
  local function parse_number()
    local start = pos
    local rest = text:sub(pos)
    local token = rest:match("^-?%d+%.?%d*[eE]?[+-]?%d*")
    if not token or token == "" then decode_error(text, pos, "bad number") end
    pos = pos + #token
    local number = tonumber(token)
    if number == nil then decode_error(text, start, "bad number") end
    return number
  end
  local function parse_array()
    pos = pos + 1
    local arr = M.json_array({})
    skip()
    if text:sub(pos, pos) == "]" then pos = pos + 1 return arr end
    while true do
      skip()
      arr[#arr + 1] = parse_value()
      skip()
      local ch = text:sub(pos, pos)
      if ch == "," then pos = pos + 1
      elseif ch == "]" then pos = pos + 1 return arr
      else decode_error(text, pos, "expected ',' or ']'") end
    end
  end
  local function parse_object()
    pos = pos + 1
    local obj = M.json_object({})
    skip()
    if text:sub(pos, pos) == "}" then pos = pos + 1 return obj end
    while true do
      skip()
      if text:sub(pos, pos) ~= '"' then decode_error(text, pos, "expected string key") end
      local key = parse_string()
      skip()
      if text:sub(pos, pos) ~= ":" then decode_error(text, pos, "expected ':'") end
      pos = pos + 1
      obj[key] = parse_value()
      skip()
      local ch = text:sub(pos, pos)
      if ch == "," then pos = pos + 1
      elseif ch == "}" then pos = pos + 1 return obj
      else decode_error(text, pos, "expected ',' or '}'") end
    end
  end
  parse_value = function()
    skip()
    local ch = text:sub(pos, pos)
    if ch == '"' then return parse_string()
    elseif ch == "{" then return parse_object()
    elseif ch == "[" then return parse_array()
    elseif ch == "-" or ch:match("%d") then return parse_number()
    elseif text:sub(pos, pos + 3) == "true" then pos = pos + 4 return true
    elseif text:sub(pos, pos + 4) == "false" then pos = pos + 5 return false
    elseif text:sub(pos, pos + 3) == "null" then pos = pos + 4 return JSON_NULL
    end
    decode_error(text, pos, "unexpected character")
  end
  local value = parse_value()
  skip()
  if pos <= len then decode_error(text, pos, "trailing data") end
  return value
end

M.json_decode = json_decode
M.json = { decode = json_decode, encode = M.json_encode, array = M.json_array,
  object = M.json_object, null = JSON_NULL }

-- ----------------------------------------------------------------------- ZIP

local function u16(s, p)
  local a, b = s:byte(p, p + 1)
  return a + b * 256
end

local function u32(s, p)
  local a, b, c, d = s:byte(p, p + 3)
  return a + b * 256 + c * 65536 + d * 16777216
end

local function p16(v)
  v = v % 65536
  return string.char(v % 256, math.floor(v / 256) % 256)
end

local function p32(v)
  v = v % 4294967296
  return string.char(v % 256, math.floor(v / 256) % 256,
    math.floor(v / 65536) % 256, math.floor(v / 16777216) % 256)
end

function M.zip_read(path)
  local raw = M.read_file(path)
  if not raw then error("cannot read zip: " .. path) end
  local eocd_pos
  local search_from = #raw
  while true do
    local found = raw:find("PK\5\6", search_from - 65557 > 0 and search_from - 65557 or 1, true)
    if not found then break end
    eocd_pos = found
    if found + 21 <= #raw then
      local comment_len = u16(raw, found + 20)
      if found + 21 + comment_len - 1 <= #raw then break end
    end
    search_from = found - 1
    if search_from < 1 then break end
  end
  if not eocd_pos then error("invalid zip (no EOCD): " .. path) end
  local count = u16(raw, eocd_pos + 10)
  local cd_offset = u32(raw, eocd_pos + 16)
  local pos = cd_offset + 1
  local entries = {}
  for _ = 1, count do
    if raw:sub(pos, pos + 3) ~= "PK\1\2" then error("bad central directory in " .. path) end
    local made = u16(raw, pos + 4)
    local flags = u16(raw, pos + 8)
    local method = u16(raw, pos + 10)
    local time = u16(raw, pos + 12)
    local date = u16(raw, pos + 14)
    local crc = u32(raw, pos + 16)
    local csize = u32(raw, pos + 20)
    local usize = u32(raw, pos + 24)
    local nlen = u16(raw, pos + 28)
    local elen = u16(raw, pos + 30)
    local clen = u16(raw, pos + 32)
    local eattr = u32(raw, pos + 38)
    local local_off = u32(raw, pos + 42)
    local name = raw:sub(pos + 46, pos + 45 + nlen)
    local extra = raw:sub(pos + 46 + nlen, pos + 45 + nlen + elen)
    local comment = raw:sub(pos + 46 + nlen + elen,
      pos + 45 + nlen + elen + clen)
    pos = pos + 46 + nlen + elen + clen
    local lpos = local_off + 1
    if raw:sub(lpos, lpos + 3) ~= "PK\3\4" then error("bad local header in " .. path) end
    local lnlen = u16(raw, lpos + 26)
    local lelen = u16(raw, lpos + 28)
    local data_start = lpos + 30 + lnlen + lelen
    local compressed = raw:sub(data_start, data_start + csize - 1)
    local data
    if method == 0 then data = compressed
    elseif method == 8 then data = M.inflate_raw(compressed)
    else error("unsupported zip compression method " .. method) end
    entries[#entries + 1] = {
      name = name, data = data, method = method, time = time, date = date,
      crc = crc, csize = csize, usize = usize, flag_bits = flags,
      external_attr = eattr, extra = extra, comment = comment,
      create_system = math.floor(made / 256), create_version = made % 256,
      extract_version = u16(raw, pos - (46 + nlen + elen + clen) + 6),
    }
  end
  return entries
end

local function dos_datetime(year, month, day, hour, minute, second)
  local date = ((year - 1980) * 512) + (month * 32) + day
  local time = (hour * 2048) + (minute * 32) + math.floor(second / 2)
  return time, date
end

function M.zip_write(path, entries, opts)
  opts = opts or {}
  local out = {}
  local central = {}
  local offset = 0
  local default_time, default_date
  local dt = opts.date_time or { 1980, 1, 1, 0, 0, 0 }
  default_time, default_date = dos_datetime(dt[1], dt[2], dt[3], dt[4], dt[5], dt[6])
  for _, entry in ipairs(entries) do
    local name = entry.name
    local data = entry.data
    local method = entry.method
    if method == nil then method = opts.method or 0 end
    local time = entry.time or default_time
    local date = entry.date or default_date
    local crc = M.crc32(data)
    local payload = method == 8 and M.deflate_raw(data, opts.level or -1) or data
    local csize = #payload
    local usize = #data
    local flags = entry.flag_bits or opts.flag_bits or 0
    local extra = entry.extra or ""
    local comment = entry.comment or ""
    local create_system = entry.create_system or opts.create_system or 3
    local create_version = entry.create_version or opts.create_version or 20
    local extract_version = entry.extract_version or opts.extract_version or 20
    local external_attr = entry.external_attr
    if external_attr == nil then external_attr = opts.external_attr or 0x1800000 end
    local local_header = "PK\3\4" .. p16(extract_version) .. p16(flags)
      .. p16(method) .. p16(time) .. p16(date) .. p32(crc) .. p32(csize)
      .. p32(usize) .. p16(#name) .. p16(#extra) .. name .. extra
    out[#out + 1] = local_header
    out[#out + 1] = payload
    local central_header = "PK\1\2"
      .. p16(create_system * 256 + create_version) .. p16(extract_version)
      .. p16(flags) .. p16(method) .. p16(time) .. p16(date) .. p32(crc)
      .. p32(csize) .. p32(usize) .. p16(#name) .. p16(#extra) .. p16(#comment)
      .. p16(0) .. p16(0) .. p32(external_attr) .. p32(offset)
      .. name .. extra .. comment
    central[#central + 1] = central_header
    offset = offset + #local_header + #payload
  end
  local central_blob = table.concat(central)
  local count = #entries
  local eocd = "PK\5\6" .. p16(0) .. p16(0) .. p16(count) .. p16(count)
    .. p32(#central_blob) .. p32(offset) .. p16(0)
  local blob = table.concat(out) .. central_blob .. eocd
  if path then
    local ok, err = M.write_file(path, blob)
    if not ok then error("cannot write zip " .. path .. ": " .. tostring(err)) end
  end
  return blob
end

-- --------------------------------------------------------------- misc helpers

function M.split_lines(text)
  local lines = {}
  if text == "" then return lines end
  text = text:gsub("\r\n", "\n"):gsub("\r", "\n")
  if text:sub(-1) == "\n" then text = text:sub(1, -2) end
  for line in (text .. "\n"):gmatch("(.-)\n") do lines[#lines + 1] = line end
  return lines
end

function M.percent_decode(s)
  return (s:gsub("%%(%x%x)", function(hex)
    return string.char(tonumber(hex, 16))
  end))
end

function M.percent_encode(s, safe)
  safe = safe or "/"
  local out = {}
  for i = 1, #s do
    local ch = s:sub(i, i)
    if ch:match("[A-Za-z0-9%-_%.~]") or safe:find(ch, 1, true) then
      out[#out + 1] = ch
    else
      out[#out + 1] = string.format("%%%02X", ch:byte())
    end
  end
  return table.concat(out)
end

function M.parse_args(argv, spec)
  -- spec: {flags={["--name"]={key="name", kind="bool"|"value"|"multi", default=...}}, positionals={"a","b"}}
  local result = {}
  for flag, def in pairs(spec.flags or {}) do
    if def.default ~= nil then result[def.key] = def.default end
    if def.kind == "multi" then result[def.key] = {} end
  end
  local pos = {}
  local i = 1
  while i <= #argv do
    local arg = argv[i]
    if arg == "--" then
      i = i + 1
      while i <= #argv do pos[#pos + 1] = argv[i]; i = i + 1 end
      break
    end
    local flag, inline = arg:match("^(%-%-[^=]+)=(.*)$")
    if not flag then flag = arg end
    local def = spec.flags and spec.flags[flag]
    if def then
      if def.kind == "bool" then
        if inline ~= nil then error("unexpected value for " .. flag) end
        result[def.key] = true
      else
        local value = inline
        if value == nil then
          i = i + 1
          value = argv[i]
          if value == nil then error("missing value for " .. flag) end
        end
        if def.kind == "multi" then
          result[def.key][#result[def.key] + 1] = value
        else
          result[def.key] = value
        end
      end
    elseif arg:sub(1, 2) == "--" then
      error("unknown option: " .. arg)
    else
      pos[#pos + 1] = arg
    end
    i = i + 1
  end
  local names = spec.positionals or {}
  if #pos < #names then
    error("missing argument: " .. names[#pos + 1])
  elseif #pos > #names then
    error("unexpected argument: " .. pos[#names + 1])
  end
  for index, name in ipairs(names) do result[name] = pos[index] end
  return result
end

function M.deepcopy(value)
  if type(value) ~= "table" then return value end
  local copy = {}
  for k, v in pairs(value) do copy[k] = M.deepcopy(v) end
  local mt = getmetatable(value)
  if mt then setmetatable(copy, mt) end
  return copy
end

return M
