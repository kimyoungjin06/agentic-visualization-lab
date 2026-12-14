"""Render a classroom prediction chart to stdout."""
import json
import math
from pathlib import Path


def chart(model):
    room = model['ambient_C']
    excess = model['initial_C'] - room
    times = range(0, model['validation_s'] + 1, 60)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 280" role="img">',
             '<title>합성 냉각 모형의 시간별 예측 온도</title>',
             '<rect width="560" height="280" fill="white"/>',
             '<g font-family="Pretendard,sans-serif" fill="#18365b" font-size="18">',
             '<text x="24" y="32">온도 (°C)</text>',
             '<text x="516" y="260">초</text>',
             '<path d="M36 224H524" stroke="#69839e" stroke-dasharray="5 4"/>',
             f'<text x="16" y="213">{room}</text>']
    for t in times:
        temp = room + excess * math.exp(-model['rate_per_s'] * t)
        x, y = 94 + 2*t, 224 - 2.5*(temp-room)
        parts.extend([f'<circle cx="{x}" cy="{y:.2f}" r="6" fill="#006aba"/>',
                      f'<text text-anchor="middle" x="{x}" y="{y-13:.2f}">{temp:.1f}</text>',
                      f'<text text-anchor="middle" x="{x}" y="260">{t}</text>'])
    return '\n'.join(parts + ['</g>', '</svg>'])


if __name__ == '__main__':
    print(chart(json.loads(Path(__file__).with_name('model.json').read_bytes())))
