# W9 unexpected approval: cause resolved

Verified against installed T3 nightly 0.1.10-nightly.20261116.4800 and Codex 0.169.0, 2026-11-17.

T3 full-access maps to dangerFullAccess plus a granular policy with sandbox_approval=false, rules=false, request_permissions=false, skill_approval=false and mcp_elicitations=true. The W9 rollout confirms those effective settings. This was not a mode inheritance failure.

Exact-version Codex source explains the exception: https://github.com/openai/codex/blob/rust-v0.169.0/codex-rs/core/src/exec_policy.rs#L446 explicitly allows dangerous-command approval prompts even with granular sandbox approval disabled. https://github.com/openai/codex/blob/rust-v0.169.0/codex-rs/shell-command/src/command_safety/is_dangerous_command.rs#L142 classifies forced rm as dangerous; tests at lines 234–238 cover rm -f, and lines 281–297 cover complex shell scripts. W9 command exec-299ae5cf-46c1-4dda-a85a-c09508fce2a4 ends with rm -f of two Fabric resource files. This accounts for its command approval at 17:06:03.993 UTC, resolved acceptForSession at 17:06:46.477 UTC.

Correction: routine source changes use focused apply_patch Update/Add/Delete operations. W9 was informed of the confirmed cause and workflow correction. No security policy, installed runtime binary, or live database was changed. Setting approval_policy=never would reject dangerous commands rather than make them execute, so it is not a suitable blanket fix. The previous permissions-mismatch hypothesis is withdrawn. Other historical prompts were not individually audited; this finding explains the inspected W9 request.
