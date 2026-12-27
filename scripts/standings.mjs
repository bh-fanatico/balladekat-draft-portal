// Turns saved rounds into the league table and the categories.
// The table includes a round in play. The categories count finished rounds only and give no points.
const sum = a => a.reduce((x, y) => x + y, 0);
const r1 = v => Math.round(v * 10) / 10;

// The normal league table: all points so far, including a round in play.
function table(managers, rounds) {
  const rank = list => managers
    .map(m => ({ id: m.id, total: sum(list.map(r => r.scores.find(s => s.id === m.id).pts)) }))
    .sort((x, y) => y.total - x.total)
    .map((t, _, all) => ({ ...t, rank: all.findIndex(o => o.total === t.total) + 1 }));
  const before = Object.fromEntries(rank(rounds.slice(0, -1)).map(t => [t.id, t.rank]));
  const latest = Object.fromEntries((rounds.at(-1)?.scores ?? []).map(s => [s.id, s.pts]));
  return rank(rounds).map(t => ({ ...t, round: latest[t.id], moved: rounds.length > 1 ? before[t.id] - t.rank : 0 }));
}

export function build(managers, rounds) {
  const done = rounds.filter(r => !r.provisional);
  const stats = managers.map(m => {
    const mine = done.map(r => r.scores.find(s => s.id === m.id));
    const pts = mine.map(s => s.pts);
    return {
      id: m.id, points: sum(pts), xpts: r1(sum(mine.map(s => s.xpts))), bench: sum(mine.map(s => s.bench)),
      lasts: 0, wins: 0,
    };
  });
  const by = Object.fromEntries(stats.map(s => [s.id, s]));
  for (const r of done) {
    const all = r.scores.map(s => s.pts);
    for (const s of r.scores) {
      const t = by[s.id];
      if (s.pts === Math.min(...all)) t.lasts++;
      if (s.pts === Math.max(...all)) t.wins++;
    }
  }
  const top = f => stats.map(s => ({ id: s.id, value: f(s) })).sort((x, y) => y.value - x.value);
  const categories = {
    konge: top(s => s.wins),
    tyveri: top(s => r1(s.points - s.xpts)),
    bundskraber: top(s => s.lasts),
    idiot: top(s => s.bench),
  };
  return { table: table(managers, rounds), categories };
}
