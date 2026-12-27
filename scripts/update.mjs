// Fetches the league, saves each finished round once, and writes site/data.json.
// Run: node scripts/update.mjs   (add --offline to rebuild from saved rounds only)
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from 'node:fs';
import { actualPoints, expectedPoints } from './points.mjs';
import { build } from './standings.mjs';

const at = p => new URL('../' + p, import.meta.url);
const read = p => JSON.parse(readFileSync(at(p)));
const write = (p, v) => writeFileSync(at(p), JSON.stringify(v));
const cfg = read('config/scoring.json'), names = read('config/names.json');
// The league number stays out of the code: anyone can look up people's real names with it. In GitHub it is the secret LEAGUE_ID.
const leagueId = process.env.LEAGUE_ID;
const STATS = ['minutes', 'goals_scored', 'assists', 'clean_sheets', 'goals_conceded', 'own_goals', 'penalties_saved', 'penalties_missed',
  'yellow_cards', 'red_cards', 'saves', 'bonus', 'expected_goals', 'expected_assists', 'expected_goals_conceded', 'defensive_contribution', 'total_points'];

async function api(path) {
  for (let attempt = 1; ; attempt++) {
    await new Promise(r => setTimeout(r, 400 * attempt)); // keep the request rate low
    let status;
    try {
      const res = await fetch('https://draft.premierleague.com/api/' + path, { signal: AbortSignal.timeout(30000) });
      if (res.ok) return await res.json();
      status = res.status;
    } catch (e) { status = e.message; }
    if (attempt === 3) throw new Error(`${path}: ${status}`);
  }
}

async function fetchAll() {
  if (!/^\d+$/.test(leagueId ?? '')) throw new Error('LEAGUE_ID is missing');
  const [details, boot, game] = [await api(`league/${leagueId}/details`), await api('bootstrap-static'), await api('game')];
  // Lineups and history use the entry ID. What is saved only has 1 to 9: the teams in order of entry ID, which stays the same all season.
  const teams = details.league_entries.filter(e => e.entry_id).sort((a, b) => a.entry_id - b.entry_id).map((e, i) => ({ ...e, id: i + 1 }));
  if (teams.length !== read('data/league.json').teams.length) throw new Error('The number of teams has changed, so the saved rounds no longer match');
  const position = Object.fromEntries(boot.elements.map(e => [e.id, cfg.positions[e.element_type]]));
  write('data/players.json', Object.fromEntries(boot.elements.map(e => [e.id, e.web_name])));
  const byEntry = {};
  for (const t of teams) byEntry[t.entry_id] = Object.fromEntries((await api(`entry/${t.entry_id}/history`)).history.map(h => [h.event, h.points]));

  const last = game.current_event ?? 0;
  mkdirSync(at('data/rounds/'), { recursive: true });
  for (let gw = details.league.start_event; gw <= last; gw++) {
    const file = `data/rounds/${gw}.json`;
    if (existsSync(at(file)) && !read(file).provisional) continue;
    const live = (await api(`event/${gw}/live`)).elements;
    const round = { gw, provisional: gw === last && !game.current_event_finished, teams: [] };
    for (const t of teams) {
      const { picks, subs } = await api(`entry/${t.entry_id}/event/${gw}`);
      round.teams.push({
        id: t.id, points: byEntry[t.entry_id][gw], subs,
        picks: picks.map(p => ({ player: p.element, slot: p.position, pos: position[p.element], stats: Object.fromEntries(STATS.map(k => [k, live[p.element]?.stats[k] ?? 0])) })),
      });
    }
    write(file, round);
    console.log(`saved round ${gw}${round.provisional ? ' (provisional)' : ''}`);
  }
  write('data/league.json', { name: details.league.name, scoring: details.league.scoring, teams: teams.map(t => ({ id: t.id, name: t.entry_name })) });
}

if (!process.argv.includes('--offline')) await fetchAll();

const league = read('data/league.json'), playerNames = read('data/players.json');
const playersIn = (r, bench) => r.teams.flatMap(t => t.picks.filter(p => (p.slot > 11) === bench).map(p => ({
  id: t.id, player: playerNames[p.player] ?? 'Ukendt', pts: p.stats.total_points, diff: Math.round((p.stats.total_points - expectedPoints(p.stats, p.pos, cfg)) * 10) / 10 })));
// Man of the Week: the player in a starting lineup who beat their xPoints by the most.
const motw = r => playersIn(r, false).sort((a, b) => b.diff - a.diff)[0];
// Players of the round, with everyone who ties. Lineups are after automatic subs, so the bench holds players who never came on.
const top = (list, f) => { const best = Math.max(...list.map(f)); return list.filter(p => f(p) === best); };
const players = r => ({ hero: top(playersIn(r, false), p => p.pts), flop: top(playersIn(r, false), p => -p.diff), bench: top(playersIn(r, true), p => p.pts).filter(p => p.pts > 0) });
const managers = league.teams.map(t => ({ id: t.id, name: names[t.id] ?? t.name, icon: existsSync(at(`site/icons/${t.id}.svg`)) }));
const rounds = readdirSync(at('data/rounds/')).map(f => read('data/rounds/' + f)).sort((a, b) => a.gw - b.gw).map(r => ({
  gw: r.gw, provisional: r.provisional, motw: motw(r), players: players(r),
  scores: r.teams.map(t => {
    const total = (bench, f) => t.picks.filter(p => (p.slot > 11) === bench).reduce((n, p) => n + f(p), 0);
    for (const p of t.picks) {
      const got = actualPoints(p.stats, p.pos, cfg);
      if (got !== p.stats.total_points) console.warn(`check: round ${r.gw} player ${p.player}: rules give ${got}, FPL says ${p.stats.total_points}`);
    }
    const lineup = total(false, p => p.stats.total_points);
    if (lineup !== t.points) console.warn(`check: round ${r.gw} team ${t.id}: lineup adds up to ${lineup}, FPL says ${t.points} (subs ${JSON.stringify(t.subs)})`);
    return { id: t.id, pts: t.points, xpts: Math.round(total(false, p => expectedPoints(p.stats, p.pos, cfg)) * 10) / 10, bench: total(true, p => p.stats.total_points) };
  }),
}));
write('site/data.json', { sample: false, managers, rounds, ...build(managers, rounds) });
console.log(`wrote site/data.json with ${rounds.length} rounds`);
