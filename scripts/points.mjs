// Player points: actual (for the sanity check) and expected (xPoints).
const n = v => Number(v) || 0;

// Parts that count the same in both versions.
function fixedPoints(s, pos, cfg) {
  const dc = cfg.defensiveContribution;
  const limit = dc.threshold[pos];
  const minutes = n(s.minutes);
  return (minutes === 0 ? 0 : minutes < 60 ? cfg.minutes.under60 : cfg.minutes.from60)
    + (pos === 'GKP' ? Math.floor(n(s.saves) / cfg.saves.per) * cfg.saves.points : 0)
    + n(s.penalties_saved) * cfg.penaltySaved
    + n(s.penalties_missed) * cfg.penaltyMissed
    + n(s.yellow_cards) * cfg.yellow
    + n(s.red_cards) * cfg.red
    + n(s.own_goals) * cfg.ownGoal
    + n(s.bonus)
    + (limit && n(s.defensive_contribution) >= limit ? dc.points : 0);
}

export function actualPoints(s, pos, cfg) {
  const gc = cfg.goalsConceded;
  return fixedPoints(s, pos, cfg)
    + n(s.goals_scored) * cfg.goal[pos]
    + n(s.assists) * cfg.assist
    + (n(s.clean_sheets) ? cfg.cleanSheet[pos] : 0)
    + (gc.positions.includes(pos) ? Math.floor(n(s.goals_conceded) / gc.per) * gc.points : 0);
}

// Goals conceded are modelled as Poisson with mean xGC, for clean sheets and
// for the deduction, so both sides of defending are expected values.
// Average number of complete pairs of goals: (mean - P(odd)) / 2.
export function expectedPoints(s, pos, cfg) {
  const gc = cfg.goalsConceded;
  if (gc.per !== 2) throw new Error('expectedPoints assumes a deduction per 2 goals conceded');
  const xgc = n(s.expected_goals_conceded);
  const pairs = (xgc - (1 - Math.exp(-2 * xgc)) / 2) / 2;
  return fixedPoints(s, pos, cfg)
    + n(s.expected_goals) * cfg.goal[pos]
    + n(s.expected_assists) * cfg.assist
    + (n(s.minutes) >= 60 ? Math.exp(-xgc) * cfg.cleanSheet[pos] : 0)
    + (gc.positions.includes(pos) ? pairs * gc.points : 0);
}
