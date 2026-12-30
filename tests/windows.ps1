# 从任意工作目录运行。只检查本包的命令，不修改系统设置。
$ErrorActionPreference = 'Stop'
$entry = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\flow.py')).Path
$pythonExe = (Get-Command -Name python -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
$sample = '修复收藏按钮重复添加的问题，禁止推送'
$output = & $pythonExe -IBS $entry plan $sample --assistant codex --format json
if ($LASTEXITCODE -ne 0) { throw '计划命令失败' }
$plan = $output | ConvertFrom-Json
if ($plan.workflow -ne 'fix' -or $plan.task -ne $sample) { throw '路由或中文输出异常' }
if ($plan.safety.executed_actions.Count -ne 0 -or $plan.safety.gates -notcontains 'git') { throw '权限检查失败' }
$output = & $pythonExe -IBS $entry skill tdd '只设计空标题用例' --format json
if ($LASTEXITCODE -ne 0) { throw '单项技能命令失败' }
$skill = $output | ConvertFrom-Json
if ($skill.skills.Count -ne 1 -or $skill.skills[0] -ne 'tdd' -or $skill.assessment.status -ne 'not_run') { throw '单项技能状态异常' }
Write-Output 'Windows 命令检查通过。中文参数、路由、安全边界、单项技能和未运行状态正常。'
