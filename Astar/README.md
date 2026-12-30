# Astar

A game that won't take me years to not finish. 

# Build 

## Windows

Tested with [python 3.14](https://www.python.org/downloads/windows/) 
This currently requires building pymunk from source, on windows with [MSVC](https://visualstudio.microsoft.com/visual-cpp-build-tools/) 
From a terminal (e.g. git bash) with virtual environment activated (automatic in vscode)
`pip install -r requirements.txt`
Optionally, for development, run 
`pip install pyright[nodejs]`

## Linux 
```
sudo apt install python3-pip python3.14-venv
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
code .
```
* Then install the recommended extensions (debug py)
* Ctrl-shift-p: `Python: select environment manager` - `venv`
* Ctrl-shift-p: `Python: select interpreter` - `./.venv/bin/python`

## Run 
```
source .venv/Scripts/activate
python astar.py 
```
Use `python astar.py --help` for command line options.

# Game Design 

## Rendering 
python [Arcade](https://api.arcade.academy/en/stable/api_docs/api/sprites.html#arcade.Sprite)
Polygon (texture) plane and line lasers, bullets 
Rotating textures for asteroids 
Distant stars at different scale are just dots of white to gray colors

## Physics 
Asteroids (and explosions) particle system. Start easy with just asteroids and splitting. 
Particles collide with player and each other and take damage,change speed, rotation. Normally the asteroids are sparse. 
Projectiles are also particles
Explosions also, but also force wave

Use pymunk.space for the ships and asteroids 
Use space.segment_query for fast projectiles without friction/impulse to detect impact 

## Collision 
Asteroids hitting each other and ship doesn't hurt too much due to large surface and low velocity.
But they are heavy so a lot of momentum  
Bullets hit fast, more damage (but low weight so no force)
Ships in the middle. Faster and medium weight. 
Lasers do heat damage, no momentum 
Explosions do heat damage and force 

## Asteroid destroyed 
Momentum partially preserved (divided) but small explosion vector in a random direction added to each new particle, which also determines the starting location inside the original. 

## Damage 
Bullets do kinetic damage 
Lasers and plasma do heat damage 
Explosions do half half 
Mostly doesnt matter except force fields stop kinetic damage and some passive mods 

Low armor requires about 3 gatling gun bullets to destroy, medium 7 and heavy 10.
One bullet is 0.5 second of weak laser, one small explosion (depending on distance fall off)  
A glancing asteroid is about 1 gatling damage, but a head on hit at full speed can be up to 5

Heat shield armor halves laser damage. 
Force field negates kinetic damage. 

# Game 

## Inspiration

* [Classic asteroids](https://www.youtube.com/watch?v=jkI7IKC-9Mo).
* [Bratwurst](https://www.youtube.com/watch?v=_Uy5QB3trQg)
* Eve Online mining 
* [Xenon II](https://www.youtube.com/watch?v=v9nD9DQwd80) weapons 


## Concept 


### Controls 
Player controls a small plane with 
- turn left right
- Accelate/decelarate 
- (perhaps boost left right optional)
- Primary fire 
- Secondary fire 

### Asteroids
The map is basically endless (circular?) blackness (with some procedural star dots in the distant background)
It's in an asteroid belt, where asteroids spawn in (near the player) and move somewhat slowly and rotate
Asteroids start as basic rock type with a random size (rather larger 5-20% of the screen) vector and rotation speed
The player can shoot the asteroids and they get damaged and break 
When they break they fall apart into smaller asteroids of different random types (depending on the size)
- More rocks 
- Metal (small hard) 
- Minerals ($)
- Ores ($)
- Dust (free cloak)
- A mysterious treasure chest (if shot, health, ammo, $, bufs 
- ...
- Space Monster (rare)


Rocks fall apart again. Minerals can be destroyed further and fall apart into gems & dust. The gems disappear and give points (money)
Ores fall apart into precious metals, base metals and dust. The precious metals disappear and give points (money)

If the rocks hit the player the ship is damaged/destroyed. The players has a number of lives. 
This is already similar to asteroid, more depth. 

## Ships 
With the money the player can buy: different ships. The basic ship is slow, medium agility, low armor, low weapon, no cost. (1+2+1+1=5)
The ships probably come best in archetypes: 
Name          | Speed    | Agility  |  Armor   | Firepower |  Cost         | Balance 
--------------|----------|----------|----------|-----------|---------------|-----
Bomber        | Medium   | Low      | Low      | Very high | Medium        | 2+1+1+4-2 = 6
Fighter       | Medium   | High     | Low      | Medium    | Medium        | 2+3+1+2-2 = 6
Corvette      | Medium   | Low      | High     | High      | High          | 2+1+3+3-3 = 6
Interceptor   | High     | Medium   | Low      | High      | High          | 3+2+1+3-3 = 6
Miner         | Low      | Low      | High     | Medium    | Low           | 1+1+4+1-1 = 6
Scout         | Very High| High     | Low      | Low       | Medium        | 4+3+1+1-2 = 7
Basic         | Low      | Medium   | Low      | Low       | None          | 1+2+2+1-0=  6
Frigate       | Low      | Low      | Very high | Very high| Very High     | 1+1+4+4-4=  6

## Stats 
Level            |   Low     |  Medium  |   High    | Very High 
-----------------|-----------|----------|-----------|--------
Speed  (m/s^2)   |  35       |  100     |   150     |    200  
Agility (deg/s)  | 270       |  360     |   540?    |    (unused)
& Maneuverability (%strafe)|   25%     |  50%     |   100%    |  
Armor (hp)       | 4000 brittle | 6000     |  8000     | 10000 + less brittle     
Cost             | 20000     | 40000   | 60000     | 100000       
Firepower   | 1   | 2 (Prim + Sec)     | 3 (Double + Sec) | 4 Double + Sec + Tertiary 
            |           | or 2xprim    | or Prim+sec+Tertiary | Or Primary + 2x Sec + Tertiary
 
Small variations between ships with the same general stat category can occur favoring further specializaton.
For example scout is slighly faster than the pirate  

 
## Ship statistics 
- Speed: mostly maximum speed in meters per second. There is only one maximum speed in space, but there's a drop off. Perhaps this is just 1/mass 
- agility: strength of thrusters (N) determines acceleration/turning speed 
- Armor: thickness/hardness determines amount of energy causing damage VS the target in kinetic collisions 
- Weapon: Number of weapon points
- Cost: Credits. Could be slightly exponential  e.g price = basic * 2^n, so a cruiser is 8x the price of a basic 
 
Each has a sprite. that just rotates, perhaps with a little engine flame to show turn/accelerate/decelerate
- 
## Weapons 
The player can also buy many weapons (see Xenon, Lager) 
### Primary 
- [x] Rail gun: fast projectile, low damage, straight, medium rate (2Hz)
- [x] Gatling, bullets at high rate, slightly slower and less damage (like 50% damage, but 6Hz)  
- [x] Canon: slower projectile (shell) 1Hz small explosion (epxlosions can cause movement to asteroids/enemies)
- [x] Laser: Line (infinite speed) low damage, straight, low rate cooldown (but sustained, red = weak, green medium, blue (cyan) high. Higher damage = longer cooldown + higher price /size) 
Secondary

### Double 
Like the primary just 2 at a time and damage slightly nerfed (25% each), perhaps in different way. Price also not doubled but 50% more 
- [x] rail gun: lower mass, see if gun 2 can have half a cycle delay 
- [x] gatling: lower rate 
- [x] canon: lower heat 
- [x] laser: lower heat 

### Secondary 

- [x] Rockets: Bought per shot (cheaper) medium big exploding unguided
- [x] Missiles: bought per shot, fast exploding guided (expensive). Will lock on nearest enemies first, then nearest asteroid  
- [x] Torpedo:  Slow expensive, guided, very big explosion 
- [ ] Mines: left behind, proximity, exploding (medium = cheap, large=expensive) 
- [ ] Laser mine: proximity left behind: Shoots aiming lasers 
- [ ] Magnetic mine: Proximity slow enemy down (and attract metal and ore asteroids and bullets) 
- [ ] Plasma: big slow blob, high damage 

### Turret 
These slot into tertiary 
- [ ] Laser turret: auto aim like laser (colors) has to check range
- [ ] Gun turret: auto aim like gatling, had to lead target and check range 
- [ ] Rocket turret has to lead ,range and have a minimum range to avoid self destruction

### Tertiary: 
- [ ] Force field: briefly invulnerable, push back bullets and asteroids. Doesnt work on lasers  
- [ ] Cloak: Briefly invisible (lose drone, missile, turret, enemy AI lock)
- [ ] Gravity beam: Pull enemy/asteroid towards you 
- [ ] Drones (Buy each), orbit player and then orbit nearest enemy in range until killed. Can still crash or get shot. Maximum 1 per weapon slot active.
- [ ] Time field: Briefly slow all particles (and yourself) down in a radius 
- [ ] Wormhole: Slow cooldown and charge, teleport far away. 
- [ ] Turbo boost (Higher maximum speed, lower agility)

Low weapons is 1 weapon, medium weapons is 1 weapon + secondary, high weapons is double primary (for double the weapon price) 

Passive modules (kind of lame except with PvP as a strategic choice): 
Heat shield (some explosive and lots laser resist)
Race stripes (higher maximum speed)
Tuning (Higher agility) 
Armor plates (3 more health) 

## Enemies 
The multi player controls in lager/bratwurst were a bit annoying and online play takes too much effort. Instead AI enemies, but they are somewhat rare (at first) 

- Pirates: enemies ship of one of those types (random) that try to shoot the player and avoid asteroids. precious metals (reward) 
- UFOs: Fast special enemies with tractor beams and shields, burst into gems 
- Monsters: Creepy enemies with a melee attack and or plasma (like Xenon II bosses)

## End of the level 

The level ends when a money target is made, dividing the progression up into a wealth race. You need to make enough money to buy new lives. Any money spent will make the next level longer? 

# Plan 
- [x] Ship sprite 
- [x] Rotate 
- [x] Stars background (to show movent) 
- [x] Accelerate/Decelerate 
- [x] Shoot bullets 
- [x] Strafe buttons
- [x] Accelerate decelerate with buttons
- [x] Camera follow
- [x] Spawn asteroids immobile within distance (5000? would need 300+ to have on average one on the screen of 500x500. Counterpoint: 4k resolution?) of player 
- [x] Bug: quick click shoots faster than rate (split trigger and cooldown)
- [x] split Space from Window 
- [x] Shoot asteroids (remain gone)
- [x] Clear asteroids too far from player, respawn on (approximately) other side/ player movement vector within ring (view radius... despawn radius) 
- [x] Respawn up to target total asteroid mass 
- [x] Asteroids move 
- [x] Asteroids rotate 
- [x] Asteroids fall apart into smaller 
- [x] Realign&rescale asteroid to fit in 64pix radius circles
- [x] Asteroids colide with player, elastic 
- [x] inelastic bounce fraction causes damage 
- [x] Command line option to change window size/WxH and document in README how to start
- [x] Background moves at a percentage of speed
- [ ] Background infinite 
- [x] Ship destroyed (small explosion)
- [x] Ship explosion does heat damage (overlap area/distance)
- [x] Add gems to 16/64 asteroids.
- [ ] Mineral sprite if gem asteroid destroyed (pick up or move to you or always get)
- [x] Money sprite. Can just be credits ₵ sign if gem asteroid "explodes". Perhaps include amount on screen. Basic sprite. Timeout after some seconds. No collision (overlayer)
- [x] Money display in HUD
- [x] Show health in HUD 
- [x] Dust particle effect/cloud when asteroid explodes
- [x] Amount of dust determined by unused debris
- [x] Use Param random for Debris options 
- [x] Metal meteorites (hard, shiny, smooth out 16/64 asteroids)
- [x] Reimplement explosion with TextureAnimation [meh, still also has self.textures]
- [x] space asteroid spawn has chance for gem and metal asteroids
- [x] Treasure (is a special graphics composition asteroid)
- [x] Loot: heart 
- [x] Simple buy screen (at any time) pauses game, space is a view, use arcade gui ?
- [x] Buy health
- [x] Buy weapon
- [x] All unguided projectile weapons (gattling, canon)
- [x] All ammo graphics
- [x] Guides projectiles
- [x] Sounds (Shoot, hit, explosion, asteroid destroyed, asteroid collision, engine sound)
- [x] Collision sound
- [x] Sound volume & pan relative to camera 
- [x] ~~Engine sound pitch with speed~~
- [x] Weapon charge delay (eg railgun, lasers, missiles) 
- [x] Speed o meter in HUD 
- [ ] Projectile sounds (besides launch sounds)
- [ ] Launch sounds start at 0, before the delay
- [x] Buy ship upgrade 
- [x] Load weapons and models from yaml/json
- [x] Weapon purchase options matches available model slots (0=single, [0,1] = double, 2=secondary, 3=tertiary, 4=module)
- [x] Global camera scale based on resolution 
- [x] Scoll wheel scale 
- [x] Zoom limits and asteroid spawn distance tweak
- [x] Respawn after death
- [ ] Death view with respawn/exit, perhaps some stats, ship damage, but mostly a breather
- [x] ~~Lives counter~~ OR ~~ship permanent damage reducing resell value~~ OR just pay for new ship (20%) 
- [x] Lasers (from ship to hit). special projectile rendering, different collision
- [x] Laser fall off range (and end at 5x range) and explosion (distance to hit location) 
- [x] Laser render line with stretched texture and alpha drop off to end (requires custom shader)
- [x] Laser pulse length 
- [x] Sell weapon explicitly
- [x] Sell ship (except if it's free)
- [x] Trade in weapon on purchase of another weapon
- [x] Trade in ship
- [ ] Trade ~~in or keep~~ weapon on trade in of sale ship, decide and price (may not be compatible)
- [x] Loot credits (yellow/gold tubes)
- [ ] Loot (metal and station): bufs (ship part looking): shield, double damage (rate or width+heat), double thrust 
- [x] All ships in shop
- [x] Double guns 
- [ ] Fix shop layout on resolutions, text cut off, widths 
- [ ] Fix Mine placement behind with some sort of weapon offset or arm time or reverse launch velocity option, would be good if they brake or start with some reverse speed but slow down.
- [x] Pirates spawn
- [x] Pirate respawn
- [x] Pirate bounties
- [x] Pirates fly towards player 
- [x] Pirates aim and shoot
- [x] Pirates spawn with random and compatible weapons and use (most of) them right
- [x] Pirates despawn or (better yet) fly off after a kill to avoid chain kills, but retaliate 
- [ ] Pirates use mines right (or don't equip them)
- [ ] Pirates avoid collisions with some simple AI (obstacle repulsion vector field)
- [ ] Reduce initial pirate threat
- [x] Space station, special (non debris) asteroid spawn. 
- [x] Space station loot is health, treasure
- [ ] Get close to station to shop instead of space bar.
- [ ] Space bases defend themselves if hit a lot / for some time with missiles 
- [ ] Turrets 
- [ ] Space bases have laser turrets
- [ ] Tertiary modules 
- [ ] Pirates use tertiary modules right (or don't equip them)
- [ ] Balance weapons price VS DPS x hit chance (rate, range, charge, agility, ammo)

## Optional
- [ ] Show primary & secondary weapon with an icon in GUI (HUD and Shop)
- [ ] Ammo count for secondary weapons
- [ ] Show ammo in HUD under ammo 
- [ ] Remaining ammo included in destroyed ship explosion 
- [ ] Loot: ammo
- [ ] Show health on damaged asteroids and bases when hurt
- [ ] Thruster agility based on physical strength and model mass (a=F/m)
- [ ] Engine exhaust locations and flames/sizes (color?) 
- [ ] Screen shake when asteroid destroyed or other explosions 
- [ ] Auto pilot = brake in the direction(s) the ship is not facing (after a delay?) instead of friction
- [ ] Pirates attack bases? 
- [ ] Mine and basic ship pirates mine
- [ ] Aliens (is a special ship with a lot of speed and agility)
- [ ] Tractor beams 
- [ ] Space monsters spawn (is an asteroid type that can also spawn in belt, it just homes in on ships)
- [ ] Game menu (exit, options, credits, load, save)
- [ ] load & save 
- [ ] Options: sound volume, window/full screen 
- [ ] Linux unicode bug (hearts, A*)
- [ ] Option realistic sound (vacuum)

# Credits 

* Ship art: Stephen Challener (Redshrike), hosted by [OpenGameArt.org](https://opengameart.org/content/space-ship-building-bits-volume-1)
* Asteroid art: warspan hosted by [OpenGameArt.org](https://opengameart.org/content/asteroid)
* Flash particle art: JoesAlotofthing hosted by [OpenGameArt.org](https://opengameart.org/content/alot-of-particles-starour-special-effect-alotofparticles19)
* Smoke particle art: Beast, hosted by [OpenGameArt.org](https://opengameart.org/content/smoke-aura)
* Space station art: [Millionth Vector](https://millionthvector.blogspot.com/p/free-sprites.html)
