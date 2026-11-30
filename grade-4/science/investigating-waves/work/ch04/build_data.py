#!/usr/bin/env python3
"""Authoring script for Chapter 4's data.js. Run: python3 -I build_data.py  (writes ../../ch04-invisible-energy/data.js).
Every `book` and `evidence` string below is copied from work/ch04/sr.txt (Reader pp. 23-26); align.py checks that.
Official keys: Activity Page 11.1 uses that agree with the Reader (radio: communicate; microwaves: cooking; X-rays and gamma rays: medical), in work/ch04/keys.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch04-invisible-energy', 'data.js')

M, R = 'Mia', 'Ms. Reyes'
def b(who, text, x, y, w): return dict(who=who, text=text, x=x, y=y, w=w, notail=True)
L2 = lambda a, ta, bb, tb: [b(a, ta, 3, 4, 40), b(bb, tb, 54, 4, 43)]
def P(n, sec, pg, img, alt, caption, bubbles, book, vocab=None, test=None, core=False):
    d = dict(n=n, sec=sec, pg=pg, img=img, alt=alt, bubbles=bubbles, caption=caption, book=book)
    if vocab: d['vocab'] = vocab
    if test: d['test'] = test
    if core: d['core'] = True
    return d

panels = [
# ---------------- a: Invisible Energy (p. 23) ----------------
P(1, 'a', 23, '01-beach-sunscreen.webp', 'On a sunny beach a girl in a sun hat rubs sunscreen on her arm while her little brother waits.',
  'On a sunny day you wear sunscreen to keep your skin from burning. But what <b>invisible energy</b> can burn your skin from far away?',
  L2(M, 'Why do I need sunscreen?', R, 'Something you cannot see can burn your skin.'),
  'When you go outdoors on a sunny day, you need to wear sunscreen to keep your skin from burning. What kind of invisible energy can burn your skin from a distance?', core=True),
P(2, 'a', 23, '02-visible-light.svg', 'A rainbow-colored band labeled visible light: all the colors humans can see.',
  'All the colors and wavelengths of light that people can see are called <b>visible light</b>.',
  L2(M, 'Visible means I can see it.', R, 'Yes. All the colors humans can see.'),
  'All the colors and all the wavelengths of light that humans can see are called visible light.', vocab=['visiblelight'], core=True),
P(3, 'a', 23, '03-reflected-color.svg', 'Sunlight with red, green and blue arrows hits a red apple. Only red bounces off to an eye; the other colors are absorbed.',
  'Remember: an object\'s color is the wavelength it <b>reflects</b>. It <b>absorbs</b> the other colors.',
  L2(M, 'The apple bounces red light to my eye.', R, 'And it absorbs the other colors.'),
  'You know that different colors have different frequencies. The color of an object is the reflection of the wavelength for that color. All other colors in the wavelength are absorbed by the object.'),
P(4, 'a', 23, '04-ultraviolet.svg', 'A rainbow band from red to violet, and past violet a dashed box with a tight wave labeled ultraviolet: we cannot see it.',
  '<b>Ultraviolet</b> waves have a <b>shorter</b> wavelength than visible violet light. There are wavelengths we cannot see!',
  L2(M, 'Light I cannot see?', R, 'Keep reading to learn more.'),
  'Ultraviolet energy waves have a shorter wavelength than visible violet light. What are the other wavelengths that we don’t see? Keep reading to learn more.', vocab=['ultraviolet'], core=True),
P(5, 'a', 23, '05-pool-sun.webp', 'Children swim in a sunny outdoor pool wearing sun hats and swim shirts while a lifeguard sits under an umbrella.',
  'Ultraviolet light waves can cause <b>sunburn</b>. That is why we protect our skin in the sun.',
  L2(M, 'Hats and swim shirts at the pool!', R, 'Ultraviolet light can cause sunburn.'),
  'Ultraviolet light waves can cause sunburn.'),
# ---------------- b: Infrared and Ultraviolet Light (p. 24) ----------------
P(6, 'b', 24, '06-infrared.svg', 'A dashed box with a long wave labeled infrared sits before the red end of a rainbow band.',
  '<b>Infrared</b> light has wavelengths <b>longer</b> than visible red light. We cannot see it, but special cameras can detect it.',
  L2(M, 'Infrared is on the other side of red.', R, 'Its wavelengths are longer than red light.'),
  'Some light has wavelengths that are longer than visible red light. This light is called infrared light. We can’t see infrared light, but special cameras can detect it.', vocab=['infrared'], core=True),
P(7, 'b', 24, '07-infrared-camera.svg', 'A dark picture from an infrared camera showing a drink labeled warmer and ice labeled cooler.',
  'Infrared cameras let us see <b>warmer and cooler</b> objects. What looks hottest here? What looks coldest?',
  L2(M, 'The drink looks hottest!', R, 'And the ice looks coldest.'),
  'Infrared cameras allow us to see warmer and cooler objects in pictures. What things in this picture look hottest? Which look coldest?'),
P(8, 'b', 24, '08-remote-tv.webp', 'A girl on a sofa points a remote control at a television.',
  'Infrared light is used in most <b>TV remote controls</b>.',
  L2(M, 'My remote uses light?', R, 'Infrared light, which you cannot see.'),
  'Infrared light is also used in most television remote controls.'),
P(9, 'b', 24, '09-remote-beam.svg', 'A remote control sends a faint red beam labeled a beam of infrared light to a TV. The words say we cannot see the beam.',
  'A <b>beam</b> of infrared light goes from the remote to the TV. When the energy hits the TV, <b>changes</b> occur.',
  L2(M, 'The beam carries energy to the TV.', R, 'And that energy causes changes.'),
  'A beam of infrared light goes from the remote to the TV, and changes occur when the energy hits the TV.', core=True),
P(10, 'b', 24, '10-infrared-heats.svg', 'Red arrows labeled infrared light hit a block of matter, which gives off wavy heat lines. The words say matter warms up.',
  'Infrared light is the kind of light that <b>heats matter</b>.',
  L2(M, 'Infrared light warms things up?', R, 'It is the kind of light that heats matter.'),
  'Infrared light is the kind of light that heats matter.'),
P(11, 'b', 24, '11-ski-sunscreen.webp', 'On a snowy mountain a father dabs sunscreen on his daughter\'s cheeks.',
  'Light with wavelengths <b>shorter</b> than visible violet light is <b>ultraviolet</b> light. Ultraviolet light from the sun causes sunburns.',
  L2(M, 'Sunscreen in the snow?', R, 'Ultraviolet light from the sun causes sunburns.'),
  'Some waves of light have wavelengths that are shorter than visible violet light. This light is called ultraviolet light. Ultraviolet light from the sun is what causes sunburns.'),
P(12, 'b', 24, '12-cloudy-beach.webp', 'On a grey, cloudy beach day a family in sun hats and long sleeves builds a sandcastle.',
  'You can get a sunburn even on <b>cold or cloudy</b> days!',
  L2(M, 'But it is cloudy today.', R, 'You can still get a sunburn.'),
  'You can get a sunburn from ultraviolet light waves even on cold or cloudy days.', core=True),
P(13, 'b', 24, '13-electromagnetic-energy.svg', 'Seven boxes in a row: radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays. The words say all of these are light energy, also called electromagnetic energy.',
  'All these wavelengths, even the ones we cannot see, are <b>light energy</b>, also called <b>electromagnetic energy</b>. And all of them can cause changes.',
  L2(M, 'They are all light?', R, 'All light energy. All can cause changes.'),
  'All these wavelengths, including visible light, are examples of light energy, also called electromagnetic energy. Keep in mind that all these wavelengths are light energy. Remember that energy causes changes. All of these forms of light are capable of causing changes.', vocab=['electromagnetic'], core=True),
# ---------------- c: Invisible Energy (p. 25) ----------------
P(14, 'c', 25, '14-wavelength-order.svg', 'Seven waves in a row from a long wave (radio waves) to a very tight one (gamma rays), with visible light in the middle.',
  'Here they are in order, from the <b>longest</b> wavelength to the <b>shortest</b>.',
  L2(M, 'Radio waves are the longest.', R, 'And gamma rays are the shortest.'),
  'Gamma rays have the shortest wavelength. Radio waves have the longest wavelengths and the lowest energy.', core=True),
P(15, 'c', 25, '15-gamma-rays.svg', 'A very tight purple wave labeled gamma rays: the shortest wavelength. They have a lot of energy.',
  '<b>Gamma rays</b> have the shortest wavelength. They have a <b>lot of energy</b>.',
  L2(M, 'Those crests are so close together!', R, 'Gamma rays have a lot of energy.'),
  'Gamma rays have the shortest wavelength. These rays have a lot of energy.'),
P(16, 'c', 25, '16-radiation-therapy.webp', 'In a calm hospital room a patient lies on a padded table under a large treatment machine while a nurse smiles nearby.',
  'Gamma rays are used in <b>radiation therapy</b> to help kill certain cells in some types of cancer.',
  L2(M, 'Doctors use gamma rays?', R, 'In radiation therapy, carefully.'),
  'They are used in radiation therapy to help kill certain cells that occur in some types of cancer.'),
P(17, 'c', 25, '17-xrays.svg', 'Three waves: ultraviolet, then X-rays in red with tighter crests, then gamma rays with the tightest crests.',
  '<b>X-rays</b> have wavelengths longer than gamma rays but shorter than ultraviolet light.',
  L2(M, 'X-rays are in the middle.', R, 'Longer than gamma rays, shorter than ultraviolet.'),
  'X-rays have wavelengths longer than gamma rays but shorter than ultraviolet light.'),
P(18, 'c', 25, '18-xray-bones.webp', 'A doctor holds up an X-ray picture of a child\'s leg bones against a bright light box.',
  'X-rays can take <b>medical images</b>, like these pictures of leg bones.',
  L2(M, 'I can see the bones inside!', R, 'X-rays can take medical images.'),
  'X-rays can be used to take medical images, such as these pictures of leg bones.', core=True),
P(19, 'c', 25, '19-microwaves.svg', 'Two waves: microwaves in red with long wavelengths above infrared with shorter wavelengths.',
  '<b>Microwaves</b> have wavelengths longer than infrared light.',
  L2(M, 'Microwaves are longer than infrared.', R, 'Yes, their wavelengths are longer.'),
  'Microwaves have wavelengths longer than infrared light.'),
P(20, 'c', 25, '20-microwave-soup.webp', 'A bowl of soup steams inside a microwave oven with its light on.',
  'Microwaves are used in kitchen appliances that <b>quickly heat food</b>.',
  L2(M, 'My soup is hot already!', R, 'Microwaves quickly heat food.'),
  'Microwaves are used in kitchen appliances that quickly heat food.', core=True),
P(21, 'c', 25, '21-radio-waves.svg', 'A long blue wave labeled radio waves: the longest wavelengths and the lowest energy.',
  '<b>Radio waves</b> have the longest wavelengths and the lowest energy.',
  L2(M, 'Those waves are so long!', R, 'The longest, and the lowest energy.'),
  'Radio waves have the longest wavelengths and the lowest energy.'),
P(22, 'c', 25, '22-radio-tower.webp', 'A tall red and white radio tower on a green hill above a small town.',
  'Radio waves can carry signals over <b>long distances</b>, so we use them for <b>communication</b>.',
  L2(M, 'That tower sends signals far away?', R, 'Radio waves carry signals over long distances.'),
  'Radio waves can carry signals over long distances, so they are used for communication.', core=True),
# ---------------- d: Electromagnetic Radiation Can Be Helpful and Harmful (p. 26) ----------------
P(23, 'd', 26, '23-phone-wifi.webp', 'A girl video-chats on a tablet at her desk while a Wi-Fi router blinks on the shelf behind her.',
  'Engineers use electromagnetic energy to solve problems. <b>Cell phones</b> and <b>Wi-Fi</b> routers use <b>radio waves</b>.',
  L2(M, 'My video chat uses radio waves?', R, 'So does the Wi-Fi router.'),
  'Many engineering designs use electromagnetic energy to solve problems. Cell phones and wireless internet routers (Wi-Fi) use radio waves.', core=True),
P(24, 'd', 26, '24-bluetooth.webp', 'Wireless headphones and a small round speaker sit beside a smartphone on a table, with no wires between them.',
  '<b>Bluetooth</b> uses radio waves to connect devices <b>without wires</b>.',
  L2(M, 'No wires at all!', R, 'Bluetooth uses radio waves.'),
  'Bluetooth® uses radio waves to connect electronic devices without wires.'),
P(25, 'd', 26, '25-ship-plane.webp', 'A big ship with a tall radio mast sails across the sea while an airplane flies overhead.',
  'Radio devices can talk to and from <b>ships at sea</b>, <b>airplanes in flight</b>, and even <b>spacecraft</b>.',
  L2(M, 'Even spacecraft?', R, 'Two-way radio can be very powerful.'),
  'Two-way radio communications can be very powerful. Radio devices can communicate to and from ships at sea, airplanes in flight, and spacecraft.'),
P(26, 'd', 26, '26-weather-radar.webp', 'A large white radar dome on a tower beside a weather station, with dark rain clouds in the distance.',
  'Radio waves are used in <b>radar</b> for tracking objects and <b>forecasting weather</b>.',
  L2(M, 'Is that how they know rain is coming?', R, 'Radar uses radio waves to forecast weather.'),
  'Radio waves are also used in radar technology for tracking objects and forecasting weather.'),
P(27, 'd', 26, '27-gps.svg', 'A phone on Earth connected by dashed lines to three satellites above.',
  '<b>GPS</b> uses <b>microwaves</b>. A phone with GPS stays in contact with a network of satellites orbiting Earth.',
  L2(M, 'My phone talks to satellites?', R, 'With GPS, using microwaves.'),
  'Microwaves are used in the network of satellites and devices that make up the Global Positioning System (GPS). A smartphone with GPS capability is in ongoing contact via electromagnetic waves with a network of satellites orbiting Earth.'),
P(28, 'd', 26, '28-some-radiation-harmful.svg', 'Three warnings: a sun labeled sunburn, an X-ray film labeled too much exposure to X-rays, and a tight wave labeled gamma rays can damage living tissue.',
  'Electromagnetic energy can be very useful, but some radiation can be <b>harmful</b>. Too much exposure to X-rays can cause some types of cancer.',
  L2(M, 'So we have to be careful.', R, 'Useful, but some radiation can be harmful.'),
  'Though electromagnetic energy can be very useful, some forms of radiation can also be harmful. You already know about sunburn. Too much exposure to X-rays can cause some types of cancer.', core=True),
P(29, 'd', 26, '29-hazard-symbol.svg', 'A yellow circle with a black three-bladed symbol: the radiation hazard symbol.',
  'Some materials are <b>radioactive</b>: they give off radiation. This <b>hazard symbol</b> warns that a material could expose you to harmful radiation.',
  L2(M, 'I have seen that sign before.', R, 'It warns of harmful radiation.'),
  'Certain materials that are called radioactive give off radiation. This hazard symbol is displayed on materials that pose a risk of exposure to harmful radiation.', vocab=['radioactive']),
P(30, 'd', 26, '30-careful-handling.webp', 'Two workers in white protective suits carefully carry a sealed metal container in a clean laboratory.',
  'Gamma rays have so much energy they can be deadly and can damage living tissue. So radioactive materials must be <b>contained and handled very carefully</b>.',
  L2(M, 'They are being so careful.', R, 'Radioactive materials must be contained and handled very carefully.'),
  'Some radiation may be in the form of gamma rays. Because of their high energy, gamma rays can be deadly to living things. This radiation can damage living tissue. Therefore, radioactive materials must be contained and handled very carefully if they are used for technology.'),
]

sections = {'a': 'Invisible Energy (page 23)', 'b': 'Infrared and Ultraviolet Light', 'c': 'Invisible Energy', 'd': 'Electromagnetic Radiation Can Be Helpful and Harmful'}

vocab = {
 'visiblelight': {'w': 'visible light', 'd': 'All the colors and all the wavelengths of light that humans can see are called visible light.'},
 'infrared': {'w': 'infrared light', 'd': 'Some light has wavelengths that are longer than visible red light. This light is called infrared light.'},
 'ultraviolet': {'w': 'ultraviolet light', 'd': 'Some waves of light have wavelengths that are shorter than visible violet light. This light is called ultraviolet light.'},
 'electromagnetic': {'w': 'electromagnetic energy', 'd': 'All these wavelengths, including visible light, are examples of light energy, also called electromagnetic energy.'},
 'radioactive': {'w': 'radioactive', 'd': 'Certain materials that are called radioactive give off radiation.'},
}

def MC(i, q, o, a, why, ev, pg, panel, sec=None):
    d = dict(id=f'mc-{i}', q=q, o=o, a=a, why=why, src='Practice', evidence=ev, pg=pg, panel=panel)
    if sec: d['sec'] = sec
    return d
def UT(key, q, o, why, ev, pg, panel, sec=None):
    d = dict(id=f'mc-ap11.1-{key}', q=q, o=o, a=0, why=why, src='Unit test', evidence=ev, pg=pg, panel=panel)
    if sec: d['sec'] = sec
    return d
mc_items = [
 MC(1, 'What do we call all the colors and wavelengths of light that humans can see?', ['Visible light', 'Infrared light', 'Ultraviolet light', 'Radio waves'], 0,
    'All the colors and all the wavelengths of light that humans can see are called visible light.', 'All the colors and all the wavelengths of light that humans can see are called visible light.', 23, 2, 'a'),
 MC(2, 'An object reflects the wavelength for its color. What happens to the other colors?', ['They are absorbed by the object', 'They turn into sound', 'They make the object glow', 'They bounce twice as far'], 0,
    'All other colors in the wavelength are absorbed by the object.', 'All other colors in the wavelength are absorbed by the object.', 23, 3, 'a'),
 MC(3, 'Compared with visible violet light, ultraviolet energy waves have...', ['A shorter wavelength', 'A louder sound', 'A slower speed', 'A warmer color'], 0,
    'Ultraviolet energy waves have a shorter wavelength than visible violet light.', 'Ultraviolet energy waves have a shorter wavelength than visible violet light.', 23, 4, 'a'),
 MC(4, 'Why do you need sunscreen on a sunny day?', ['To keep your skin from burning', 'To help you see in the dark', 'To make your skin glow', 'To keep sand off your feet'], 0,
    'When you go outdoors on a sunny day, you need to wear sunscreen to keep your skin from burning.', 'When you go outdoors on a sunny day, you need to wear sunscreen to keep your skin from burning.', 23, 1, 'a'),
 MC(5, 'What is infrared light?', ['Light with wavelengths longer than visible red light', 'A kind of sound', 'Light that only the moon gives off', 'A color you can see in a rainbow'], 0,
    'Some light has wavelengths that are longer than visible red light. This light is called infrared light.', 'Some light has wavelengths that are longer than visible red light.', 24, 6, 'b'),
 MC(6, 'What do infrared cameras allow us to see?', ['Warmer and cooler objects in pictures', 'Sounds in the air', 'Radio signals from ships', 'Bones inside the body'], 0,
    'Infrared cameras allow us to see warmer and cooler objects in pictures.', 'Infrared cameras allow us to see warmer and cooler objects in pictures.', 24, 7, 'b'),
 MC(7, 'Infrared light is also used in most...', ['Television remote controls', 'Kitchen sinks', 'Bicycle bells', 'Garden hoses'], 0,
    'Infrared light is also used in most television remote controls.', 'Infrared light is also used in most television remote controls.', 24, 8, 'b'),
 MC(8, 'Which kind of light is the kind that heats matter?', ['Infrared light', 'Visible violet light', 'Radio waves', 'X-rays'], 0,
    'Infrared light is the kind of light that heats matter.', 'Infrared light is the kind of light that heats matter.', 24, 10, 'b'),
 MC(9, 'What causes sunburns?', ['Ultraviolet light from the sun', 'Infrared light from a remote', 'Radio waves from a tower', 'Sound waves from thunder'], 0,
    'Ultraviolet light from the sun is what causes sunburns.', 'Ultraviolet light from the sun is what causes sunburns.', 24, 11),
 MC(10, 'Can you get a sunburn on a cold or cloudy day?', ['Yes, from ultraviolet light waves', 'Only on hot days', 'Clouds stop every kind of light', 'Only at night'], 0,
    'You can get a sunburn from ultraviolet light waves even on cold or cloudy days.', 'You can get a sunburn from ultraviolet light waves even on cold or cloudy days.', 24, 12),
 MC(11, 'Light energy is also called...', ['Electromagnetic energy', 'Sound energy', 'Chemical energy', 'Motion energy'], 0,
    'All these wavelengths are examples of light energy, also called electromagnetic energy.', 'All these wavelengths, including visible light, are examples of light energy, also called electromagnetic energy.', 24, 13),
 MC(12, 'Which waves have the shortest wavelength?', ['Gamma rays', 'Radio waves', 'Microwaves', 'Infrared light'], 0,
    'Gamma rays have the shortest wavelength.', 'Gamma rays have the shortest wavelength.', 25, 15, 'c'),
 MC(13, 'Which waves have the longest wavelengths and the lowest energy?', ['Radio waves', 'Gamma rays', 'X-rays', 'Ultraviolet light'], 0,
    'Radio waves have the longest wavelengths and the lowest energy.', 'Radio waves have the longest wavelengths and the lowest energy.', 25, 21, 'c'),
 MC(14, 'Where do X-rays fit?', ['Longer than gamma rays, shorter than ultraviolet light', 'Longer than radio waves', 'The same as visible light', 'Longer than microwaves'], 0,
    'X-rays have wavelengths longer than gamma rays but shorter than ultraviolet light.', 'X-rays have wavelengths longer than gamma rays but shorter than ultraviolet light.', 25, 17, 'c'),
 MC(15, 'Microwaves have wavelengths longer than...', ['Infrared light', 'Radio waves', 'Every other wave', 'Sound'], 0,
    'Microwaves have wavelengths longer than infrared light.', 'Microwaves have wavelengths longer than infrared light.', 25, 19),
 MC(16, 'What do gamma rays have a lot of?', ['Energy', 'Color', 'Sound', 'Water'], 0,
    'Gamma rays have the shortest wavelength. These rays have a lot of energy.', 'These rays have a lot of energy.', 25, 15, 'c'),
 UT('radio', 'What are radio waves used for?', ['Communication', 'Taking pictures of bones', 'Quickly heating food', 'Radiation therapy'],
    'Radio waves can carry signals over long distances, so they are used for communication.', 'Radio waves can carry signals over long distances, so they are used for communication.', 25, 22),
 UT('microwaves', 'What are microwaves used for in the kitchen?', ['Quickly heating food', 'Taking pictures of bones', 'Changing TV channels', 'Radiation therapy'],
    'Microwaves are used in kitchen appliances that quickly heat food.', 'Microwaves are used in kitchen appliances that quickly heat food.', 25, 20),
 UT('xrays', 'What can X-rays be used for?', ['Taking medical images, such as pictures of leg bones', 'Quickly heating food', 'Changing TV channels', 'Forecasting weather'],
    'X-rays can be used to take medical images, such as these pictures of leg bones.', 'X-rays can be used to take medical images, such as these pictures of leg bones.', 25, 18, 'c'),
 UT('gamma', 'How are gamma rays used in medicine?', ['In radiation therapy, to help kill certain cells in some types of cancer', 'To quickly heat food', 'To change TV channels', 'To connect headphones'],
    'Gamma rays are used in radiation therapy to help kill certain cells that occur in some types of cancer.', 'They are used in radiation therapy to help kill certain cells that occur in some types of cancer.', 25, 16),
 MC(17, 'What do cell phones and Wi-Fi routers use?', ['Radio waves', 'Gamma rays', 'X-rays', 'Ultraviolet light'], 0,
    'Cell phones and wireless internet routers (Wi-Fi) use radio waves.', 'Cell phones and wireless internet routers (Wi-Fi) use radio waves.', 26, 23, 'd'),
 MC(18, 'What does Bluetooth use to connect electronic devices without wires?', ['Radio waves', 'Infrared cameras', 'X-rays', 'Gamma rays'], 0,
    'Bluetooth uses radio waves to connect electronic devices without wires.', 'Bluetooth® uses radio waves to connect electronic devices without wires.', 26, 24),
 MC(19, 'Radio devices can communicate to and from which of these?', ['Ships at sea, airplanes in flight, and spacecraft', 'Only rooms in the same house', 'Only the moon', 'Only fish'], 0,
    'Radio devices can communicate to and from ships at sea, airplanes in flight, and spacecraft.', 'Radio devices can communicate to and from ships at sea, airplanes in flight, and spacecraft.', 26, 25, 'd'),
 MC(20, 'Radar technology uses radio waves for what?', ['Tracking objects and forecasting weather', 'Cooking dinner', 'Taking pictures of bones', 'Making sunscreen'], 0,
    'Radio waves are also used in radar technology for tracking objects and forecasting weather.', 'Radio waves are also used in radar technology for tracking objects and forecasting weather.', 26, 26, 'd'),
 MC(21, 'Which waves are used in the network of satellites and devices that make up GPS?', ['Microwaves', 'Sound waves', 'Gamma rays', 'Infrared light'], 0,
    'Microwaves are used in the network of satellites and devices that make up the Global Positioning System (GPS).', 'Microwaves are used in the network of satellites and devices that make up the Global Positioning System (GPS).', 26, 27),
 MC(22, 'Too much exposure to X-rays can cause what?', ['Some types of cancer', 'Stronger bones', 'Better eyesight', 'A louder voice'], 0,
    'Too much exposure to X-rays can cause some types of cancer.', 'Too much exposure to X-rays can cause some types of cancer.', 26, 28, 'd'),
 MC(23, 'Why can gamma rays be deadly to living things?', ['Because of their high energy', 'Because they are cold', 'Because they are loud', 'Because they are visible'], 0,
    'Because of their high energy, gamma rays can be deadly to living things.', 'Because of their high energy, gamma rays can be deadly to living things.', 26, 30),
 MC(24, 'How must radioactive materials be treated if they are used for technology?', ['Contained and handled very carefully', 'Left out in the open', 'Mixed with water', 'Thrown away at home'], 0,
    'Radioactive materials must be contained and handled very carefully if they are used for technology.', 'Therefore, radioactive materials must be contained and handled very carefully if they are used for technology.', 26, 30),
 MC(25, 'What do radioactive materials give off?', ['Radiation', 'Sound', 'Water', 'Seeds'], 0,
    'Certain materials that are called radioactive give off radiation.', 'Certain materials that are called radioactive give off radiation.', 26, 29),
]

def TF(i, stmt, val, why, ev, sec=None):
    m = dict(id=f'tf-{i}', evidence=ev)
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf_items = [
 TF(1, 'People can see infrared light.', False, 'A fib. We can’t see infrared light, but special cameras can detect it (p. 24).', 'We can’t see infrared light, but special cameras can detect it.', 'b'),
 TF(2, 'Ultraviolet light waves can cause sunburn.', True, 'Yes (p. 23).', 'Ultraviolet light waves can cause sunburn.', 'a'),
 TF(3, 'The color of an object is the reflection of the wavelength for that color.', True, 'Yes. The other colors are absorbed (p. 23).', 'The color of an object is the reflection of the wavelength for that color.'),
 TF(4, 'Infrared light has wavelengths shorter than visible violet light.', False, 'A fib. Infrared wavelengths are longer than visible red light (p. 24).', 'Some light has wavelengths that are longer than visible red light.'),
 TF(5, 'A beam of infrared light goes from the remote to the TV.', True, 'Yes. Changes occur when the energy hits the TV (p. 24).', 'A beam of infrared light goes from the remote to the TV, and changes occur when the energy hits the TV.', 'b'),
 TF(6, 'You can only get a sunburn on hot days.', False, 'A fib. You can get a sunburn even on cold or cloudy days (p. 24).', 'You can get a sunburn from ultraviolet light waves even on cold or cloudy days.'),
 TF(7, 'All of these forms of light are capable of causing changes.', True, 'Yes. Energy causes changes (p. 24).', 'All of these forms of light are capable of causing changes.', 'b'),
 TF(8, 'Radio waves have the shortest wavelengths.', False, 'A fib. Radio waves have the longest wavelengths (p. 25).', 'Radio waves have the longest wavelengths and the lowest energy.', 'c'),
 TF(9, 'Gamma rays are used in radiation therapy.', True, 'Yes. They help kill certain cells in some types of cancer (p. 25).', 'They are used in radiation therapy to help kill certain cells that occur in some types of cancer.'),
 TF(10, 'X-rays can be used to take medical images.', True, 'Yes, such as pictures of leg bones (p. 25).', 'X-rays can be used to take medical images, such as these pictures of leg bones.', 'c'),
 TF(11, 'Microwaves have wavelengths shorter than infrared light.', False, 'A fib. Microwaves have wavelengths longer than infrared light (p. 25).', 'Microwaves have wavelengths longer than infrared light.'),
 TF(12, 'Radio waves can carry signals over long distances.', True, 'Yes. So they are used for communication (p. 25).', 'Radio waves can carry signals over long distances, so they are used for communication.'),
 TF(13, 'Bluetooth uses X-rays to connect devices.', False, 'A fib. Bluetooth uses radio waves (p. 26).', 'Bluetooth® uses radio waves to connect electronic devices without wires.', 'd'),
 TF(14, 'Radio waves are used in radar for forecasting weather.', True, 'Yes, and for tracking objects (p. 26).', 'Radio waves are also used in radar technology for tracking objects and forecasting weather.', 'd'),
 TF(15, 'Every form of radiation is completely safe.', False, 'A fib. Some forms of radiation can also be harmful (p. 26).', 'Though electromagnetic energy can be very useful, some forms of radiation can also be harmful.', 'd'),
 TF(16, 'Gamma rays can damage living tissue.', True, 'Yes. Because of their high energy (p. 26).', 'This radiation can damage living tissue.'),
 TF(17, 'Radio devices can communicate with spacecraft.', True, 'Yes, and with ships at sea and airplanes in flight (p. 26).', 'Radio devices can communicate to and from ships at sea, airplanes in flight, and spacecraft.'),
 TF(18, 'Cell phones use radio waves.', True, 'Yes. So do Wi-Fi routers (p. 26).', 'Cell phones and wireless internet routers (Wi-Fi) use radio waves.'),
 TF(19, 'Infrared light is the kind of light that heats matter.', True, 'Yes (p. 24).', 'Infrared light is the kind of light that heats matter.'),
]

def TR(i, myth, who, o, why, ev, pg, panel, flip=False):
    o = o[::-1] if flip else o
    return dict(id=f'trap-{i}', myth=myth, q=f'{who} says, “{myth}” What does the book say?', o=o, a=(1 if flip else 0), why=why, src='Practice', evidence=ev, pg=pg, panel=panel)
traps = [
 TR(1, 'You can skip sunscreen when it is cold or cloudy.', 'Sam', ['You can get a sunburn from ultraviolet light waves even on cold or cloudy days', 'Sunburns happen only on hot days'],
    'Ultraviolet light can burn you even on cold or cloudy days.', 'You can get a sunburn from ultraviolet light waves even on cold or cloudy days.', 24, 12),
 TR(2, 'Radio waves have the most energy of all.', 'Ana', ['Radio waves have the longest wavelengths and the lowest energy', 'Radio waves have the most energy'],
    'Radio waves have the lowest energy. Gamma rays have a lot of energy.', 'Radio waves have the longest wavelengths and the lowest energy.', 25, 21, True),
 TR(3, 'Only the light I can see counts as light energy.', 'Max', ['All these wavelengths, including visible light, are examples of light energy', 'Only visible light is light energy'],
    'Infrared, ultraviolet, X-rays, gamma rays, microwaves and radio waves are all light energy too.', 'All these wavelengths, including visible light, are examples of light energy, also called electromagnetic energy.', 24, 13),
 TR(4, 'Radiation is always bad for us.', 'Zoe', ['Many engineering designs use electromagnetic energy to solve problems', 'Radiation is never useful'],
    'Electromagnetic energy can be very useful, though some forms of radiation can be harmful.', 'Many engineering designs use electromagnetic energy to solve problems.', 26, 23, True),
 TR(5, 'X-rays are safe no matter how much you get.', 'Leo', ['Too much exposure to X-rays can cause some types of cancer', 'Any amount of X-rays is safe'],
    'X-rays are useful for medical images, but too much exposure can cause some types of cancer.', 'Too much exposure to X-rays can cause some types of cancer.', 26, 28),
 TR(6, 'Wireless headphones work with no waves at all.', 'Kim', ['Bluetooth uses radio waves to connect electronic devices without wires', 'Wireless headphones use no waves'],
    'Bluetooth uses radio waves to connect devices without wires.', 'Bluetooth® uses radio waves to connect electronic devices without wires.', 26, 24, True),
 TR(7, 'Infrared light is just a red you can see.', 'Raj', ['Infrared light has wavelengths longer than visible red light', 'Infrared is a red color in the rainbow'],
    'Infrared light has wavelengths longer than visible red light. We cannot see it, but special cameras can detect it.', 'Some light has wavelengths that are longer than visible red light.', 24, 6),
]

cause = [
 dict(id='cause-1', cause='Infrared energy from the remote hits the TV', effect='Changes occur', evidence='A beam of infrared light goes from the remote to the TV, and changes occur when the energy hits the TV.'),
 dict(id='cause-2', cause='Ultraviolet light from the sun', effect='Sunburns', evidence='Ultraviolet light from the sun is what causes sunburns.'),
 dict(id='cause-3', cause='Too much exposure to X-rays', effect='Some types of cancer', evidence='Too much exposure to X-rays can cause some types of cancer.'),
 dict(id='cause-4', cause='Gamma rays have high energy', effect='They can be deadly to living things', evidence='Because of their high energy, gamma rays can be deadly to living things.'),
 dict(id='cause-5', cause='Radio waves can carry signals over long distances', effect='They are used for communication', evidence='Radio waves can carry signals over long distances, so they are used for communication.'),
]
order = dict(title='Put the waves in order: longest wavelength to shortest', prompt='Tap the waves from the longest wavelength to the shortest.', steps=[
 dict(id='o1', text='Radio waves', evidence='Radio waves have the longest wavelengths and the lowest energy.'),
 dict(id='o2', text='Microwaves', evidence='Radio waves have the longest wavelengths and the lowest energy.', after='o1'),
 dict(id='o3', text='Infrared light', evidence='Microwaves have wavelengths longer than infrared light.', after='o2'),
 dict(id='o4', text='Visible light', evidence='Some light has wavelengths that are longer than visible red light. This light is called infrared light.', after='o3'),
 dict(id='o5', text='Ultraviolet light', evidence='Some waves of light have wavelengths that are shorter than visible violet light. This light is called ultraviolet light.', after='o4'),
 dict(id='o6', text='X-rays', evidence='X-rays have wavelengths longer than gamma rays but shorter than ultraviolet light.', after='o5'),
 dict(id='o7', text='Gamma rays', evidence='Gamma rays have the shortest wavelength.', after='o6'),
])

deep = [
 dict(id='deep-1', level='why', q='Why should you wear sunscreen even on a cloudy day?',
      premises=[dict(text='Ultraviolet light from the sun is what causes sunburns.', pg=24), dict(text='You can get a sunburn from ultraviolet light waves even on cold or cloudy days.', pg=24)],
      starter='I should wear sunscreen on a cloudy day because...',
      look=[dict(point='Ultraviolet light from the sun causes sunburns.', pg=24), dict(point='You can get a sunburn even on cold or cloudy days.', pg=24), dict(point='We cannot see ultraviolet light.', pg=23)],
      talk='Tell a grown-up one time you might forget sunscreen, and why you should not.'),
 dict(id='deep-2', level='compare', q='How are infrared light and ultraviolet light alike, and how are they different?',
      premises=[dict(text='Some light has wavelengths that are longer than visible red light.', pg=24), dict(text='Some waves of light have wavelengths that are shorter than visible violet light.', pg=24)],
      starter='They are alike because... They are different because...',
      look=[dict(point='Both are light we cannot see.', pg=23), dict(point='Infrared is longer than red; ultraviolet is shorter than violet.', pg=24), dict(point='Infrared heats matter; ultraviolet causes sunburns.', pg=24)],
      talk='Which one would you use to change the TV channel? Which one do you protect your skin from?'),
 dict(id='deep-3', level='whatif', q='What if there were no radio waves? What might be different in your day?',
      premises=[dict(text='Cell phones and wireless internet routers (Wi-Fi) use radio waves.', pg=26), dict(text='Radio waves are also used in radar technology for tracking objects and forecasting weather.', pg=26)],
      starter='Without radio waves, my day might...',
      look=[dict(point='Phones and Wi-Fi might not work.', pg=26), dict(point='Weather forecasts from radar might not be possible.', pg=26), dict(point='Ships and airplanes might not be able to talk by radio.', pg=26)],
      talk='Which radio-wave device would you miss the most?'),
 dict(id='deep-4', level='judge', q='Is electromagnetic energy more helpful or more harmful? Use facts from the book.',
      premises=[dict(text='Many engineering designs use electromagnetic energy to solve problems.', pg=26), dict(text='Though electromagnetic energy can be very useful, some forms of radiation can also be harmful.', pg=26)],
      starter='I think it is more... because...',
      look=[dict(point='It helps: phones, radar, GPS, microwaves, medical images.', pg=26), dict(point='It can harm: sunburn, too many X-rays, gamma rays.', pg=26), dict(point='Radioactive materials must be handled very carefully.', pg=26)],
      talk='Which fact from the book is your best reason?'),
]

tryIt = [
 dict(id='try-1', sec='a', title='Sunscreen check', steps=['Before you go outside on a sunny day, ask a grown-up for sunscreen.', 'Look at the sky. Is it sunny or cloudy?', 'Put sunscreen on your arms and face either way.'],
      look='When you go outdoors on a sunny day, you need to wear sunscreen to keep your skin from burning.', evidence='When you go outdoors on a sunny day, you need to wear sunscreen to keep your skin from burning.', pg=23),
 dict(id='try-2', sec='b', title='The remote control beam', steps=['Look at the front end of a TV remote control.', 'Press a button while you watch it. Can you see any light come out?', 'Point it at the TV and press a button again. What changes on the TV?'],
      look='A beam of infrared light goes from the remote to the TV, and changes occur when the energy hits the TV.', evidence='A beam of infrared light goes from the remote to the TV, and changes occur when the energy hits the TV.', pg=24),
 dict(id='try-3', sec='a', title='Color check', steps=['In daylight, look at a red apple, a green leaf and a yellow banana.', 'Each one looks a different color. Which color of light does each one send back to your eyes?', 'Talk about it with a grown-up.'],
      look='The color of an object is the reflection of the wavelength for that color.', evidence='The color of an object is the reflection of the wavelength for that color.', pg=23),
 dict(id='try-4', sec='d', title='Radio wave hunt', steps=['Walk around your home with a grown-up.', 'Find a cell phone, a Wi-Fi router, and any Bluetooth headphones or speakers.', 'Count how many things you found.'],
      look='Cell phones and wireless internet routers (Wi-Fi) use radio waves.', evidence='Cell phones and wireless internet routers (Wi-Fi) use radio waves.', pg=26),
]

probes = [
 dict(id='probe-1', ch=4, ask='Name two kinds of light we cannot see, and say where each sits next to visible light.', listenFor='Infrared: longer wavelengths than red. Ultraviolet: shorter wavelengths than violet.', commonWrong='Swapping them, or saying infrared is a red you can see.', fix='Show the infrared and ultraviolet diagrams.',
      evidence='Some light has wavelengths that are longer than visible red light.', pg=24, panel=6),
 dict(id='probe-2', ch=4, ask='Why can you get a sunburn on a cloudy day?', listenFor='Ultraviolet light from the sun causes sunburns, even on cold or cloudy days.', commonWrong='"You can only get sunburned when it is hot."', fix='Show the ski and cloudy beach panels.',
      evidence='You can get a sunburn from ultraviolet light waves even on cold or cloudy days.', pg=24, panel=12),
 dict(id='probe-3', ch=4, ask='Put these in order from longest to shortest wavelength: radio waves, gamma rays, visible light, X-rays.', listenFor='Radio waves, visible light, X-rays, gamma rays.', commonWrong='Putting gamma rays first because they are "strongest".', fix='Play the order game together.',
      evidence='Gamma rays have the shortest wavelength.', pg=25, panel=14),
 dict(id='probe-4', ch=4, ask='Tell me one helpful use of radio waves and one helpful use of X-rays.', listenFor='Radio: phones, Wi-Fi, Bluetooth, radar, communication. X-rays: medical images of bones.', commonWrong='Saying microwaves are used for radar (the Reader says radio waves).', fix='Show the radar and X-ray panels.',
      evidence='Radio waves are also used in radar technology for tracking objects and forecasting weather.', pg=26, panel=26),
 dict(id='probe-5', ch=4, ask='Why must radioactive materials be handled very carefully?', listenFor='They give off radiation; gamma rays have high energy, can be deadly and can damage living tissue.', commonWrong='"Because they are hot."', fix='Show the hazard symbol and careful-handling panels.',
      evidence='Because of their high energy, gamma rays can be deadly to living things.', pg=26, panel=30),
]

LESSON = dict(
 meta=dict(standard=2, pages='23 to 26', requireRefs=True, science=True, targets=dict(mc=28, tf=18, checkpoints=4)),
 sections=sections, panels=panels,
 bq=dict(question='What are some different kinds of light waves?', placeholder='Some light waves are...', boardTitle='The Big Question: four groups', reasons=[
   ['Visible light', 'All the colors humans can see, from red to violet.', 2],
   ['Infrared and ultraviolet', 'Infrared is longer than red and heats matter; ultraviolet is shorter than violet and causes sunburns.', 6],
   ['Radio waves and microwaves', 'Radio waves are the longest and carry signals; microwaves heat food and help GPS.', 21],
   ['X-rays and gamma rays', 'X-rays take medical images; gamma rays are the shortest and have a lot of energy.', 15]],
   summary='Light energy, also called electromagnetic energy, comes in many wavelengths. Only visible light can be seen. The others are invisible: radio waves, microwaves, infrared, ultraviolet, X-rays and gamma rays. All of them can cause changes, and some can be harmful.'),
 vocab=vocab, cards=['visiblelight', 'infrared', 'ultraviolet', 'electromagnetic', 'radioactive'], matchWords=True,
 tf=dict(mode='fib', title='Fact or Fib', intro='Is it a fact or a fib? Decide, and the book will tell you.', items=tf_items),
 traps=traps,
 mc=dict(mode='boss', title='Boss quiz', intro=f'{len(mc_items)} questions about invisible energy.', items=mc_items),
 cause=cause, order=order, deep=deep, tryIt=tryIt, probes=probes,
 badge=dict(name='Wave Spotter'),
)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(LESSON, indent=1, ensure_ascii=False) + ';\n')
print('wrote', os.path.relpath(OUT), len(panels), 'panels', len(mc_items), 'mc', len(tf_items), 'tf', len(traps), 'traps')
