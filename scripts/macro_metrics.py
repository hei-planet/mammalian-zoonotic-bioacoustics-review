#!/usr/bin/env python3
"""Compute review-derived metrics from matching published class results."""
import csv
from statistics import mean
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
# Tabak Table 3: model's external tests, class-wise weighted metrics across tests.
TABAK = [
    (.77,.99,.86),(.97,.92,.94),(.97,.95,.96),(.99,.73,.84),
    (.94,.84,.88),(.95,.94,.94),(.49,.89,.63),(.20,.29,.24),(.96,.99,.97),
]
# Kobayashi Table 6: all 31 classes (30 species plus noise), nested CV means, percentages.
KOBAYASHI = [
    (96.9,96.9,96.9),(95.8,98.1,96.9),(96.3,96.6,96.4),(98.5,98.8,98.6),
    (98.7,94.8,96.7),(96.7,97.8,97.2),(98.6,97.8,98.2),(96.6,94.8,95.7),
    (97.6,96.3,96.9),(98.2,98.6,98.4),(99.8,98.8,99.3),(97.2,95.7,96.4),
    (94.3,98.3,96.0),(96.7,96.4,96.6),(98.4,99.3,98.9),(96.0,81.5,86.5),
    (98.9,99.4,99.1),(97.9,95.9,96.8),(96.5,94.0,95.2),(93.0,90.0,91.4),
    (98.6,98.1,98.4),(99.1,99.0,99.0),(98.1,98.8,98.4),(98.6,91.7,94.3),
    (99.2,99.1,99.2),(98.0,99.7,98.8),(99.2,96.8,98.0),(83.5,87.0,84.5),
    (96.1,87.9,91.7),(92.3,93.4,92.8),(99.0,99.0,99.0),
]
# Alipek Figure 11a: three-species test matrix averaged over five runs.
ALIPEK = [[25652,46,3],[99,887,0],[27,3,3]]
# Bandara Figure 7a: four-species held-out XGBoost test matrix.
BANDARA = [[9,0,0,0],[0,4,1,1],[2,0,10,1],[0,1,1,8]]
# Mahbub Figure 6: chart-transcribed class-level values. Separate evaluation
# context from the paper's main mean F1 (0.9578); not inserted into mixed row.
MAHBUB = [
    (1,1,1),(.9167,1,.9565),(.875,.875,.875),(1,.96,.9796),
    (1,.9815,.9907),(.9833,.9833,.9833),(.9873,.963,.975),(.9881,.994,.991),
]

def macro(rows, scale=1):
    return dict(zip(('Precision','Recall','F1 Score'),
                    (mean(col)/scale for col in zip(*rows))))

def from_matrix(m):
    n = sum(map(sum,m))
    rows = []
    for i,r in enumerate(m):
        tp=r[i]; fn=sum(r)-tp; fp=sum(row[i] for row in m)-tp; tn=n-tp-fn-fp
        rows.append((tp/(tp+fp),tp/(tp+fn),tn/(tn+fp),2*tp/(2*tp+fp+fn)))
    return {'Accuracy':sum(m[i][i] for i in range(len(m)))/n,
            **dict(zip(('Precision','Recall','Specificity','F1 Score'),map(mean,zip(*rows))))}

def selected():
    kob=macro(KOBAYASHI,100)
    del kob['F1 Score'] # already published as macro F1
    band=from_matrix(BANDARA)
    del band['Accuracy'] # already published rounded to 82%
    return {'9':macro(TABAK),'12':from_matrix(ALIPEK),'13':kob,'17':band}

def main():
    with (ROOT/'data/processed/study_extraction.csv').open(newline='',encoding='utf-8-sig') as f:
        rows={r['id']:r for r in csv.DictReader(f)}
    for ident, metrics in selected().items():
        print(rows[ident]['Authors'].split(',')[0],{k:round(v,4) for k,v in metrics.items()})
        for metric,value in metrics.items():
            assert abs(float(rows[ident][metric])-round(value,4))<1e-8, (ident,metric)
    print('Mahbub Figure 6 (separate descriptive audit, not pooled with main result):', macro(MAHBUB))
    print('Verified extracted derived values.')
if __name__=='__main__':main()
