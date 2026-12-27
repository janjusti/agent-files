#!/usr/bin/env python3
"""Block common Git commands that publish changes remotely."""

import json
import re
import sys


PATH_ARG = r"""(?:"[^"\n]*"|'[^'\n]*'|[^"'\s;&|()]+)"""
GIT_PUBLISH = re.compile(
    r"(?:^|[\s;&|\n(])(?:command\s+)?(?:/[^\s;&|()]+/)?git\s+"
    rf"(?:(?:-C|-c|--git-dir|--work-tree)\s+{PATH_ARG}\s+|"
    rf"(?:--git-dir|--work-tree)={PATH_ARG}\s+|"
    r"(?:--no-pager|--no-optional-locks|--literal-pathspecs)\s+)*"
    r"(?:push|send-email|lfs\s+push|svn\s+dcommit)(?=$|[\s;&|()<>])"
)


def deny(reason, client):
    if client == "codex":
        result = {"hookSpecificOutput": {"hookEventName": "PreToolUse",
                  "permissionDecision": "deny", "permissionDecisionReason": reason}}
    else:
        result = {"decision": "deny", "reason": reason}
    json.dump(result, sys.stdout)


event = json.load(sys.stdin)
client = sys.argv[1] if len(sys.argv) > 1 else "legacy"
if client == "codex":
    command = event.get("tool_input", {}).get("command")
elif client == "agy":
    command = event.get("toolCall", {}).get("args", {}).get("CommandLine")
else:
    command = event.get("toolInput", {}).get("command")
if not isinstance(command, str) or event.get("toolInputTruncated"):
    deny("Não foi possível verificar o comando de terminal completo.", client)
elif GIT_PUBLISH.search(command):
    deny("Publicação remota bloqueada: commits e branches locais são permitidos, mas push e envio remoto não são.", client)
else:
    json.dump({}, sys.stdout)
