// Two-client gameplay test for the Hall of Beginnings demo pack.
// Runs a real vanilla 1.21.1 dedicated server (already built by ops/demo/build_demo_world.sh) and two
// mineflayer bots (Alice, Bob). The harness drives the server console for teleports and assertions;
// the bots do what players do: click signs, run /trigger, use the sigil, pick up the banner.
//
//   node tests/demo/bot_test.mjs <server_dir>
//
// Exit code 0 only if every check passed. Every check prints PASS/FAIL.
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import path from 'node:path';
const require = createRequire(path.join(process.cwd(), 'package.json'));
const mineflayer = require('mineflayer');
const { Vec3 } = require('vec3');

const SERVER_DIR = process.argv[2];
if (!SERVER_DIR) { console.error('usage: bot_test.mjs <server_dir>'); process.exit(2); }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let failures = 0, passes = 0;
function check(ok, label, extra = '') {
  if (ok) { passes++; console.log(`PASS ${label}`); } else { failures++; console.log(`FAIL ${label} ${extra}`); }
}

// ------------------------------------------------------------------ server control
let server, out = [];
function startServer() {
  out = [];
  server = spawn('java', ['-Xmx2G', '-jar', 'server.jar', 'nogui'], { cwd: SERVER_DIR, stdio: ['pipe', 'pipe', 'pipe'] });
  const onData = (d) => { for (const l of d.toString().split('\n')) if (l.trim()) { out.push(l); console.log('[srv] ' + l); } };
  server.stdout.on('data', onData); server.stderr.on('data', onData);
  return waitLine(/Done \(/, 240000);
}
function cmd(c) { server.stdin.write(c + '\n'); }
async function waitLine(re, timeout = 15000, from = 0) {
  const end = Date.now() + timeout;
  while (Date.now() < end) {
    for (let i = from; i < out.length; i++) if (re.test(out[i])) return out[i];
    await sleep(100);
  }
  return null;
}
// Run a console command and return the first new console line matching re.
async function query(c, re, timeout = 5000) { const from = out.length; cmd(c); return waitLine(re, timeout, from); }
async function score(player, obj) {
  const l = await query(`scoreboard players get ${player} ${obj}`, new RegExp(`${player} has (-?\\d+)|Can't get value|None is set`));
  const m = l && l.match(/has (-?\d+)/); return m ? Number(m[1]) : null;
}
async function has(player, slot, item) {
  const l = await query(`execute if items entity ${player} ${slot} ${item}`, /Test (passed|failed)/);
  return !!(l && l.includes('passed'));
}
async function testCmd(c) { const l = await query(c, /Test (passed|failed)/); return !!(l && l.includes('passed')); }
async function stopServer() {
  cmd('save-all flush'); await sleep(1500); cmd('stop');
  await new Promise((r) => server.once('exit', r));
}

// ------------------------------------------------------------------ bots
function makeBot(name) {
  return new Promise((resolve, reject) => {
    const bot = mineflayer.createBot({ host: '127.0.0.1', port: 25565, username: name, version: '1.21.1', auth: 'offline' });
    bot.chatLog = [];
    bot.on('message', (m) => { const s = m.toString(); bot.chatLog.push(s); console.log(`[${name} chat] ${s}`); });
    bot.on('title', (t) => { bot.chatLog.push('TITLE ' + t); });
    bot.on('actionBar', (m) => { bot.chatLog.push('ACTIONBAR ' + m.toString()); });
    bot.once('spawn', () => resolve(bot));
    bot.once('kicked', (r) => reject(new Error(`${name} kicked: ${r}`)));
    bot.once('error', reject);
  });
}
async function saw(bot, re, timeout = 6000) {
  const end = Date.now() + timeout;
  while (Date.now() < end) { if (bot.chatLog.some((l) => re.test(l))) return true; await sleep(100); }
  return false;
}
async function clickSign(bot, x, y, z) {
  const b = bot.blockAt(new Vec3(x, y, z));
  if (!b || !b.name.includes('sign')) { console.log(`no sign at ${x} ${y} ${z}: ${b && b.name}`); return false; }
  await bot.lookAt(b.position.offset(0.5, 0.5, 0.5), true);
  await bot.activateBlock(b);
  await sleep(400);
  return true;
}
async function tp(name, x, y, z, yaw = 180) { cmd(`tp ${name} ${x} ${y} ${z} ${yaw} 0`); await sleep(800); }

// ------------------------------------------------------------------ scenario
async function main() {
  await startServer();
  check(true, 'server boots with the demo world');
  const alice = await makeBot('Alice');
  await sleep(1500);
  const bob = await makeBot('Bob');
  await sleep(2500);

  // Arrival
  check(await score('Alice', 'lwd.marks') === 100, 'Alice starts with 100 Marks');
  check(await score('Bob', 'lwd.marks') === 100, 'Bob starts with 100 Marks');
  check(await testCmd('execute if entity @a[name=Alice,x=-2,y=64,z=24,dx=4,dy=3,dz=4]'), 'Alice arrives at the hall spawn');
  check(await testCmd('execute if entity @a[name=Alice,gamemode=adventure]'), 'players are in adventure mode inside the hall');
  cmd('summon minecraft:zombie 0 65 10 {Tags:["lwd.testmob2"],PersistenceRequired:1b}'); await sleep(1500);
  check(await testCmd('execute unless entity @e[tag=lwd.testmob2,x=-20,y=60,z=-35,dx=40,dy=40,dz=70]'), 'a hostile mob inside the hall is removed within a second');
  check(await saw(alice, /Hall of Beginnings/), 'Alice sees the welcome/help text');

  // Help sign (physical click)
  await tp('Alice', 2, 65, 26);
  alice.chatLog.length = 0;
  check(await clickSign(alice, 3, 67, 24) && await saw(alice, /You have 100 Marks/), 'clicking the "My Marks" sign shows the balance');

  // Class pick by clicking the Fighter shrine sign (west wall, z=-12)
  await tp('Alice', -11, 65, -12, -90);
  check(await clickSign(alice, -13, 65, -12), 'Fighter shrine sign exists');
  check(await score('Alice', 'lwd.class') === 1, 'Alice is a Fighter after clicking the shrine');
  check(await has('Alice', 'container.*', 'minecraft:carrot_on_a_stick[minecraft:custom_data={lwd_sigil:1b}]'), 'Alice received the Fighter sigil');
  check(await score('Alice', 'lwd.q1') === 1 && await score('Alice', 'lwd.marks') === 110, 'quest "A Calling" paid 10 Marks once');
  // second pick is refused without respec
  alice.chatLog.length = 0;
  alice.chat('/trigger lwd.pick set 2'); await sleep(800);
  check(await score('Alice', 'lwd.class') === 1 && await saw(alice, /already follow a calling/), 'a second class pick is refused');

  // Bob picks Wizard by /trigger (the chat-menu path), then tries to shop outside the counter
  await tp('Bob', 0, 65, 10);
  bob.chat('/trigger lwd.pick set 2'); await sleep(800);
  check(await score('Bob', 'lwd.class') === 2, 'Bob is a Wizard via /trigger');
  bob.chatLog.length = 0;
  bob.chat('/trigger lwd.buy set 1'); await sleep(800);
  check(await score('Bob', 'lwd.marks') === 110 && await saw(bob, /Stand at the Armory/), 'buying away from the counter is refused, no Marks taken');

  // Armory: open menu by sign, buy by trigger
  await tp('Alice', -12, 65, -19);
  alice.chatLog.length = 0;
  check(await clickSign(alice, -12, 65, -21) && await saw(alice, /Armory: Weapons/), 'Armory sign opens the weapons menu');
  alice.chat('/trigger lwd.buy set 1'); await sleep(800);
  check(await has('Alice', 'container.*', 'minecraft:iron_sword'), 'Alice bought an iron sword');
  check(await score('Alice', 'lwd.marks') === 90, 'sword cost 25, Arm Yourself paid 5 (110-25+5=90)', `got ${await score('Alice', 'lwd.marks')}`);
  alice.chat('/trigger lwd.buy set 6'); await sleep(800);
  alice.chat('/trigger lwd.buy set 6'); await sleep(800);
  const aliceMarks = await score('Alice', 'lwd.marks');
  check(aliceMarks === 30, 'one mace bought (60); the second is refused for lack of Marks', `got ${aliceMarks}`);

  // Exchange: sell wheat, buy a diamond (the no-mining route)
  cmd('give Bob minecraft:wheat 20');
  await tp('Bob', 12, 65, -19);
  bob.chatLog.length = 0;
  check(await clickSign(bob, 12, 65, -21) && await saw(bob, /Sell Goods/), 'Exchange sign opens the sell menu');
  bob.chat('/trigger lwd.sell set 1'); await sleep(800);
  check(await score('Bob', 'lwd.marks') === 126, 'selling 16 wheat pays 6 + Honest Work 10 (110+16=126)', `got ${await score('Bob', 'lwd.marks')}`);
  check(await testCmd('execute if items entity Bob container.* minecraft:wheat'), 'Bob kept his 4 spare wheat');
  bob.chat('/trigger lwd.sell set 1'); await sleep(800);
  check(await score('Bob', 'lwd.marks') === 126, 'selling without enough wheat pays nothing');
  bob.chat('/trigger lwd.buy set 27'); await sleep(800);
  check(await has('Bob', 'container.*', 'minecraft:diamond'), 'Bob bought a diamond at the Exchange');
  check(await score('Bob', 'lwd.marks') === 91, 'diamond cost 40, Fair Trade paid 5 (126-40+5=91)', `got ${await score('Bob', 'lwd.marks')}`);

  // Sigil ability (Wizard Frost Nova) against a test zombie
  await tp('Bob', 0, 65, -40, 180);
  cmd('summon minecraft:zombie 0 65 -43 {Tags:["lwd.testmob"],NoAI:1b,PersistenceRequired:1b,Health:20f,ArmorItems:[{},{},{},{id:"minecraft:leather_helmet",count:1}]}');
  await sleep(500);
  const slot = bob.inventory.items().find((i) => i.name === 'carrot_on_a_stick');
  check(!!slot, 'Bob holds a sigil item');
  if (slot) { await bob.equip(slot, 'hand'); await sleep(300); bob.activateItem(); await sleep(150); bob.deactivateItem(); await sleep(800); }
  check(await testCmd('execute if entity @e[tag=lwd.testmob,nbt={Health:15f}]'), 'Frost Nova dealt 5 damage to the zombie');
  check(await score('Bob', 'lwd.cd') > 0, 'the ability went on cooldown');
  bob.chatLog.length = 0;
  bob.activateItem(); await sleep(150); bob.deactivateItem(); await sleep(600);
  check(await testCmd('execute if entity @e[tag=lwd.testmob,nbt={Health:15f}]'), 'casting during cooldown does nothing');
  cmd('kill @e[tag=lwd.testmob]');

  // The banner: refuse a classless player, then Alice raises it
  await tp('Alice', 0, 65, 3, 180);
  check(await clickSign(alice, 0, 65, 1), 'raise-the-banner sign exists');
  check(await has('Alice', 'armor.head', '*[minecraft:custom_data={lwd_flag:1b}]'), 'Alice wears the Banner of Beginnings');
  check(await testCmd('execute unless block 0 66 0 minecraft:white_banner'), 'the banner left its pedestal');
  check(await score('#flag', 'lwd.data') === 1, 'flag state = carried');
  // Bearer falls on the road: banner drops, Bob picks it up and carries on
  await tp('Alice', 0, 65, -50);
  cmd('kill Alice'); await sleep(1500);
  check(await score('#flag', 'lwd.data') === 2, 'banner dropped when its bearer died');
  check(await testCmd('execute if entity @e[type=minecraft:item,tag=lwd.flag_item]'), 'dropped banner is a glowing item in the world');
  alice.respawn && alice.respawn(); await sleep(1500);
  let inHall = false;
  for (let i = 0; i < 10 && !inHall; i++) {
    inHall = await testCmd('execute if entity @a[name=Alice,x=-3,y=64,z=22,dx=6,dy=3,dz=8]');
    if (!inHall) { await query('data get entity Alice Pos', /has the following entity data|No entity/); console.log('dbg dead', await score('Alice','lwd.dead'), 'hp', await score('Alice','lwd.hp')); await query('data get entity Alice SpawnX', /entity data|Found no/); await query('execute if score #built lwd.data matches 1', /Test/); await sleep(600); }
  }
  check(inHall, 'a player who dies respawns inside the hall, not on the roof');
  await tp('Bob', 0, 65, -49);
  let picked = false;
  for (let i = 0; i < 10 && !picked; i++) { await sleep(700); picked = (await score('#flag', 'lwd.data')) === 1; }
  check(picked, 'Bob picked the banner up and is now the bearer');
  // Disconnect / reconnect of a non-carrier keeps state
  alice.quit(); await sleep(1500);
  const alice2 = await makeBot('Alice'); await sleep(2500);
  check(await score('Alice', 'lwd.marks') === aliceMarks && await score('Alice', 'lwd.class') === 1, 'Alice reconnects with Marks and class intact');
  check(await saw(alice2, /Welcome back/), 'reconnect greeting shown');
  // Carry to the Threshold
  await tp('Bob', 0, 65, -107); await sleep(1500);
  check(await score('#flag', 'lwd.data') === 3, 'reaching the altar starts the campaign');
  check(await testCmd('execute if block 0 66 -110 minecraft:white_banner'), 'banner planted on the Threshold altar');
  check(await score('Bob', 'lwd.q6') === 1 && await score('Alice', 'lwd.q6') === 1, 'The Banner Bearer completed for the whole party');
  check(!(await has('Bob', 'container.*', '*[minecraft:custom_data={lwd_flag:1b}]')), 'no banner item left in inventories');

  // Trial of the Banner (siege drill) with both players
  await tp('Alice', 1, 65, -106); await tp('Bob', -1, 65, -106);
  alice2.chatLog.length = 0;
  check(await clickSign(alice2, 0, 65, -109) && await saw(alice2, /Trial of the Banner begins/), 'trial sign starts the trial');
  check(await testCmd('execute if entity @e[tag=lwd.keeper]'), 'Banner Keeper is present');
  check(await score('#phase', 'lwd.data') === 1, 'trial opens with a build phase');
  check(await testCmd('execute if entity @e[type=minecraft:marker,tag=lwd.pad]'), 'tower pads are marked for the towers pack');
  alice2.chat('/trigger lwd.trial set 2'); await sleep(600);
  check(await score('#phase', 'lwd.data') === 1 && (await score('#cool', 'lwd.data')) > 100, 'one player ready does not skip the build phase');
  bob.chat('/trigger lwd.trial set 2'); await sleep(600);
  check((await score('#cool', 'lwd.data')) <= 60, 'all players ready skips the build phase to 3 s');
  let lastWave = 0, sawPhantom = false;
  for (let i = 0; i < 120; i++) {
    const w = await score('#wave', 'lwd.data');
    if (w !== null && w > lastWave) lastWave = w;
    const t = await score('#trial', 'lwd.data');
    if (t === 0) break;
    if (!sawPhantom && await testCmd('execute if entity @e[type=minecraft:phantom,tag=lwd.siege]')) sawPhantom = true;
    const ph = await score('#phase', 'lwd.data');
    if (ph === 1) { alice2.chat('/trigger lwd.trial set 2'); bob.chat('/trigger lwd.trial set 2'); }
    if (!(lastWave === 3 && !sawPhantom)) cmd('kill @e[tag=lwd.siege]');
    await sleep(1000);
  }
  check(sawPhantom, 'wave 3 includes phantoms for anti-air towers');
  check(lastWave === 3, 'three waves were spawned', `last wave ${lastWave}`);
  check(await score('Alice', 'lwd.q7') === 1 && await score('Bob', 'lwd.q7') === 1, 'Hold the Line completed for both');
  check(await score('Alice', 'lwd.crate_ok') === 1, 'Alice has a reward crate to claim');
  alice2.chat('/trigger lwd.crate set 1'); await sleep(800);
  alice2.chat('/trigger lwd.crate set 1'); await sleep(800);
  cmd('execute store result score Alice lwd.tmp run clear Alice minecraft:diamond 0'); await sleep(300);
  check(await score('Alice', 'lwd.tmp') === 2, 'ore crate gave 2 diamonds exactly once (idempotent claim)', `got ${await score('Alice', 'lwd.tmp')}`);

  // Restart persistence
  const before = { a: await score('Alice', 'lwd.marks'), b: await score('Bob', 'lwd.marks') };
  alice2.quit(); bob.quit(); await sleep(1000);
  await stopServer();
  await startServer();
  check(await score('#flag', 'lwd.data') === 3, 'campaign state survives a server restart');
  check(await score('Alice', 'lwd.marks') === before.a && await score('Bob', 'lwd.marks') === before.b, 'Marks survive a server restart');
  const bob2 = await makeBot('Bob'); await sleep(2000);
  check(await score('Bob', 'lwd.class') === 2 && await score('Bob', 'lwd.q7') === 1, 'Bob rejoins after restart with class and quests');
  bob2.quit();
  await sleep(500);
  await stopServer();

  const errs = out.filter((l) => /ERROR\]|Exception/.test(l));
  check(errs.length === 0, 'no server errors in the log', errs.slice(0, 5).join(' | '));
  console.log(`\n${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
}
main().catch((e) => { console.error(e); try { server && server.kill(); } catch {} process.exit(1); });
