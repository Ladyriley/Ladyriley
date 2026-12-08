#!/usr/bin/env python3
import json, sys
from pathlib import Path

FIELDS = ['title','medium','context','evidence','evidence_gap','synthetic_label','consent','risks','distribution']

def review(data):
    missing = [k for k in FIELDS if not data.get(k)]
    evidence = data.get('evidence', [])
    if not isinstance(evidence, list):
        missing.append('evidence (must be a list)')
        evidence = []
    for i, item in enumerate(evidence, 1):
        if not isinstance(item, dict) or any(not item.get(k) for k in ('claim','source','status')):
            missing.append(f'evidence[{i}] (claim, source, status required)')
    label = str(data.get('synthetic_label', ''))
    warnings = []
    if 'AI' not in label.upper() and '合成' not in label:
        warnings.append('合成标记应直接写明 AI 或「合成」。')
    if any(str(x.get('status','')).lower() in ('unverified','待核实') for x in evidence if isinstance(x,dict)):
        warnings.append('存在未核实主张；发布前逐条人工核查。')
    return missing, warnings

def main():
    if len(sys.argv) != 2:
        raise SystemExit('用法: python3 review.py case.json')
    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise SystemExit('JSON 顶层必须是对象')
    missing, warnings = review(data)
    lines = ['# Synthetic Queer Memory · 案例审查', '', f"案例：{data.get('title','未填写')}", '', f"字段检查：{'incomplete' if missing else 'complete'}。此结果不代表史实或伦理审核。", '', '## 待补字段']
    lines += ['- ' + x for x in missing] or ['- 无']
    lines += ['', '## 提醒'] + (['- ' + x for x in warnings] or ['- 仍需人工核对史料、授权与传播风险。'])
    lines += ['', '## 人工决定', '- 结论：ready / revise / hold（待填写）', '- 史料核查者、日期与异议：（待填写）', '- 社群审阅与授权范围：（待填写）', '- 撤回或纠错方式：（待填写）']
    out = path.with_name('review.md')
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(out)
    return 1 if missing else 0

if __name__ == '__main__':
    sys.exit(main())
