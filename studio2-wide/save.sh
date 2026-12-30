#!/bin/bash
# ./save.sh "message" : commits code and state on branch blockycky and pushes (never force)
cd /home/claude/ai-drama-studio; git add studio2-wide log.json PLAYBOOK.md ideas.md; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012XxxNoVby6VedM5XNWdhGA"; git pull -q --rebase && git push origin HEAD:blockycky 2>&1 | tail -1
