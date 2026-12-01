"""Transition matrix image for the final paper. Usage: python scripts/paper_matrix.py paper"""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'DejaVu Serif', 'mathtext.fontset': 'dejavuserif'})
out = sys.argv[1]
fig = plt.figure(figsize=(5.2, 2.2))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 10.4)
ax.set_ylim(0, 4.4)
ax.axis('off')
ink, gray = '#1b1b1b', '#6b6b6b'
# P =
ax.text(0.35, 1.75, r'$P\ =$', fontsize=22, color=ink, va='center')
# column labels
ax.text(5.15, 3.85, 'next: make', fontsize=12, color=gray, ha='center', style='italic')
ax.text(7.75, 3.85, 'next: miss', fontsize=12, color=gray, ha='center', style='italic')
# row labels
ax.text(3.45, 2.55, 'make', fontsize=12, color=gray, ha='right', va='center', style='italic')
ax.text(3.45, 0.95, 'miss', fontsize=12, color=gray, ha='right', va='center', style='italic')
ax.text(3.45, 3.85, 'current', fontsize=12, color=gray, ha='right', style='italic')
# brackets
for x, s in ((3.85, 1), (9.05, -1)):
    ax.plot([x + 0.3 * s, x, x, x + 0.3 * s], [3.35, 3.35, 0.15, 0.15], color=ink, lw=1.6)
# entries
for txt, x, y in ((r'$a$', 5.15, 2.55), (r'$1-a$', 7.75, 2.55), (r'$b$', 5.15, 0.95), (r'$1-b$', 7.75, 0.95)):
    ax.text(x, y, txt, fontsize=22, color=ink, ha='center', va='center')
fig.savefig(f'{out}/transition_matrix.png', dpi=300, facecolor='white')
fig.savefig(f'{out}/transition_matrix.pdf', facecolor='white')
print('saved')
