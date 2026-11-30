#!/usr/bin/env python3
"""Authoring script for Chapter 5's data.js. Run: python3 -I build_data.py  (writes ../../ch05-codes-and-signals/data.js).
Every `book` and `evidence` string is copied from work/ch05/sr.txt (Reader pp. 27-32); align.py checks that.
Official keys: Activity Page 12.1 (Morse code key: sound waves; lighthouse and traffic signal: light waves; two-way radio and cell phone: radio waves)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch05-codes-and-signals', 'data.js')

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
# a: Codes and Signals (p. 27)
P(1, 'a', 27, '01-smile.webp', 'In a sunny playground a girl smiles warmly at a friend, who smiles back.',
  'People communicate in many ways. A <b>smile</b> sends a message: it tells your friend you are happy.',
  L2(M, 'I smiled, and she smiled back!', R, 'Your smile sent a message without any words.'),
  'People communicate with each other in many ways. If you smile at a friend, the friend knows that you are happy. Your smile sends a message that tells how you feel.', core=True),
P(2, 'a', 27, '02-nod-shake.webp', 'At a kitchen table a girl nods yes while her younger brother shakes his head no.',
  'A <b>nod</b> means yes. Shaking your head from side to side means no.',
  L2(M, 'Nod means yes.', R, 'And a head shake means no.'),
  'If you nod, your friend knows that you mean “yes.” If you shake your head from side to side, you communicate the message “no.”'),
P(3, 'a', 27, '03-wave-goodbye.webp', 'At a front door a girl waves goodbye to a friend walking away, who waves back.',
  'Waving your hand as you leave means <b>goodbye</b>.',
  L2(M, 'Bye! See you tomorrow!', R, 'Your wave means goodbye.'),
  'If you wave your hand as you leave, your friend understands that it means “goodbye.”'),
P(4, 'a', 27, '04-gestures-photo.webp', 'A smiling grandmother gives a big thumbs-up.',
  'Smiling, nodding, headshaking and waving are <b>gestures</b>. A gesture is a movement of part of the body to communicate an idea or emotion.',
  [b(M, 'She looks so happy!', 3, 70, 30), b(R, 'That is a gesture. What is she trying to communicate?', 74, 50, 24)],
  'Smiling, nodding, headshaking, and waving are gestures. These are ways that people communicate when they are together. A gesture is a movement of a part of the body to communicate an idea or emotion. Most gestures are made with your hands or your head.', vocab=['gesture'], core=True),
# b: Symbols Are Ways of Communicating (p. 28)
P(5, 'b', 28, '05-speaking.webp', 'Two children talk on a park bench; one is in mid-sentence while the other listens.',
  'Another way to communicate is to <b>speak</b>. Your voice makes sounds that you and your listener understand as words.',
  L2(M, 'Talking is communicating too!', R, 'Your words carry your ideas.'),
  'One way is to speak. You use your voice to make sounds that you and your listener understand as words. The words combine to form messages. The messages contain the ideas you want to share with others.'),
P(6, 'b', 28, '06-letters-are-symbols.svg', 'The letters C, A and T in three boxes. The words say each letter is a symbol, and letters are symbols that form words.',
  'Written words use <b>symbols</b>. The alphabet is a set of letters, and each letter is a symbol.',
  L2(M, 'Letters make words.', R, 'Each letter is a symbol.'),
  'The written word uses symbols. The alphabet is a set of letters we use for written languages. Each letter in the alphabet is a symbol.', core=True),
P(7, 'b', 28, '07-letter-email.webp', 'A girl writes a letter with a pencil at a desk; a laptop and a phone lie beside her.',
  'You do not even have to be close to communicate. You can send <b>written words</b> in a letter, an e-mail or a text message.',
  L2(M, 'I am writing to my cousin far away.', R, 'Written words travel far.'),
  'You don’t even have to be close to communicate. Humans have many ways to send information to others who are far away. The most familiar way you might know to do this is to use written words in a letter, an e-mail, or a text message.'),
P(8, 'b', 28, '08-symbol.svg', 'A simple house-shaped mark with an arrow to a picture of a real house. The words say a symbol is a visible object or mark that stands for something else.',
  'A <b>symbol</b> is a visible object or mark that stands for something else. Symbols represent ideas.',
  L2(M, 'A mark can stand for something else?', R, 'Yes. Symbols represent ideas.'),
  'A symbol is a visible object or mark that stands for something else. Symbols represent ideas. Letters are symbols that form words.', vocab=['symbol'], test='A symbol is a visible object or mark that stands for something else.', core=True),
P(9, 'b', 28, '09-rock-carvings.webp', 'An ancient desert rock wall carved with simple shapes of animals, people and spirals.',
  'Thousands of years ago, some people <b>carved symbols into rock</b> to communicate ideas.',
  L2(M, 'Someone carved these long ago!', R, 'Symbols carved into rock carried ideas.'),
  'Thousands of years ago, some people used symbols carved into rock to communicate ideas.'),
P(10, 'b', 28, '10-books.webp', 'A cozy library corner full of colorful books, with children reading on cushions.',
  'Because of written symbols, people can communicate <b>over long distances</b> and even <b>over time</b>.',
  L2(M, 'Some of these books are very old.', R, 'Symbols let ideas travel over time.'),
  'We can then send those symbols to different places or publish them in books or magazines. We can draw them on cave walls or on paper. Because of written symbols, people can communicate over long distances and even over time.'),
# c: Codes Are Ways to Communicate (p. 29)
P(11, 'c', 29, '11-code-is-a-pattern.svg', 'A row of dots and dashes. The words say a code is a pattern of symbols, patterns you see or hear.',
  'A <b>code</b> is a pattern of symbols. Codes can be patterns you <b>see</b>, like letters or numbers, or patterns you <b>hear</b>.',
  L2(M, 'Dots and dashes make a pattern.', R, 'A pattern of symbols is a code.'),
  'A code is a pattern of symbols. Codes can be patterns that you see, such as letters or numbers, or something that you hear, such as the clicking sounds of Morse code.', vocab=['code', 'pattern'], core=True),
P(12, 'c', 29, '12-morse-key.webp', 'A hand presses an old brass telegraph key on a wooden desk; coiled wires run away from it.',
  'Morse code sends dots and dashes as <b>long or short clicking sounds</b>. The sounds can be sent through electrical wires.',
  L2(M, 'Click, click-click!', R, 'Those clicks travel through the wires.'),
  'The dots and dashes are translated into a pattern of long or short clicking sounds. The sounds can be sent through electrical wires.'),
P(13, 'c', 29, '13-dots-and-dashes.svg', 'A dot and a dash, labeled. The words say Morse code uses patterns of dots and dashes that stand for letters and numbers.',
  '<b>Morse code</b> uses patterns of dots and dashes that stand for letters and numbers.',
  L2(M, 'So dots and dashes make letters?', R, 'And numbers too.'),
  'Morse code uses patterns of dots and dashes that stand for letters and numbers.'),
P(14, 'c', 29, '14-samuel-morse.webp', 'An inventor in 1830s clothes tests a clicking device connected by wires in his workshop.',
  'Morse code was invented by <b>Samuel Morse</b> in the <b>1830s</b>. People used it to talk over long distances before radio and telephones.',
  L2(M, 'That was a long time ago!', R, 'Before radio and telephones were invented.'),
  'Morse code was invented by Samuel Morse in the 1830s. People used Morse code to communicate over long distances before radio communication and telephones were invented.', core=True),
P(15, 'c', 29, '15-dot-and-dash-clicks.svg', 'A dot is one yellow click. A dash is one click followed by two empty boxes for a pause.',
  'A <b>dot</b> is one short click. A <b>dash</b> is a click followed by a pause the length of two more clicks.',
  L2(M, 'A dash has a long pause.', R, 'The length of two more clicks.'),
  'The coded message was transmitted using a clicking device. A “dot” is one short click. A “dash” is a click followed by a pause the length of two more clicks.'),
# d: Signals Transfer Information / Signals You Can See (p. 30)
P(16, 'd', 30, '16-lighthouse.webp', 'A lighthouse on a rocky shore shines a bright beam far out over the dark sea toward a small boat.',
  'A <b>signal</b> is the way a word, symbol or code is sent over a distance. A lighthouse projects a bright, flashing light out to sea.',
  L2(M, 'That light is a signal?', R, 'It is sent as light waves to keep boats safe.'),
  'A signal is the way that a word, symbol, or code is sent over a distance. A lighthouse projects a bright, flashing light out to sea. The lighthouse’s lamp is the source of the light waves.', vocab=['signal'], core=True),
P(17, 'd', 30, '17-sailors-chart.webp', 'Two sailors in a boat cabin look at a distant flashing lighthouse while one points at a sea chart.',
  'Sailors watch the flashes and recognize the <b>pattern</b> as a code. They use a chart to <b>decode</b> the signal and find out exactly where they are.',
  L2(M, 'They are reading the light!', R, 'The chart helps them decode the signal.'),
  'Sailors detect the light waves and observe any patterns they see. They recognize patterns as symbols or codes. Sailors look at a chart to help them decode each signal and find out their exact location.'),
P(18, 'd', 30, '18-lighthouse-patterns.svg', 'Two rows of on and off flashes over time, labeled lighthouse 1 and lighthouse 2, each with a different pattern.',
  'Every lighthouse uses a <b>unique pattern</b> of flashes.',
  L2(M, 'Their patterns are different.', R, 'Every lighthouse has its own.'),
  'Every lighthouse uses a unique pattern of flashes.', core=True),
P(19, 'd', 30, '19-traffic-light.webp', 'At a city corner a red traffic light glows; the cars wait at the line while people cross.',
  'A <b>traffic light</b> is another kind of signal. It helps drivers move safely and keeps traffic flowing.',
  L2(M, 'The cars are all waiting.', R, 'A traffic light is a signal too.'),
  'A traffic light is another kind of signal. Traffic lights help drivers move safely in different directions. They also help keep traffic flowing.'),
P(20, 'd', 30, '20-traffic-light-colors.svg', 'A traffic light with red, yellow and green lights. The words say the colors let drivers know whether they should stop, go, or begin to slow down.',
  'A traffic light flashes red, green or yellow. These colors tell drivers whether to <b>stop</b>, <b>go</b>, or <b>begin to slow down</b>.',
  L2(M, 'The colors tell drivers what to do.', R, 'Stop, go, or begin to slow down.'),
  'It flashes red, green, or yellow. These colors let drivers know whether they should stop, go, or begin to slow down.', core=True),
# e: Signals You Can Hear (p. 31)
P(21, 'e', 31, '21-foggy-foghorn.webp', 'A thick fog hides a lighthouse; a big horn on its wall points out to sea toward a faint boat.',
  'What if sailors cannot see the light, in the day or on foggy nights? Every lighthouse also has a <b>foghorn</b> that makes a loud sound.',
  L2(M, 'The fog hides the light!', R, 'So the foghorn sends a sound instead.'),
  'But what about during the day or on foggy nights when sailors can’t see the light? Every lighthouse also has a foghorn. A foghorn makes a loud sound that can be heard far from land.', core=True),
P(22, 'e', 31, '22-foghorn-pattern.svg', 'A horn sends out groups of sound waves in a pattern.',
  'Each foghorn makes its own <b>unique pattern of sounds</b>. Sailors listen to it to figure out where they are.',
  L2(M, 'A sound pattern, like the light pattern.', R, 'Sound waves sent out in a pattern.'),
  'Each foghorn makes its own unique pattern of sounds. Sailors can listen to the signal and figure out their location. This is an example of sound waves sent out in a pattern to communicate information.'),
P(23, 'e', 31, '23-telegraph-office.webp', 'An operator in an old telegraph office taps a key while wires run out of the window to tall poles.',
  'Morse code is sent by <b>telegraph</b>, a device that moves electrical signals through wires. Samuel Morse helped develop it in <b>1836</b>.',
  L2(M, 'The wires go all the way outside.', R, 'The telegraph sends signals through wires.'),
  'It is sent by telegraph. A telegraph is a device that moves electrical signals from one place to another through wires. Samuel Morse worked with other inventors to develop the telegraph in 1836.', core=True),
P(24, 'e', 31, '24-phone-call.webp', 'A girl on her sofa talks happily into a phone.',
  'Telephones use <b>electrical energy</b>. When you speak into a phone, your voice makes sounds.',
  L2(M, 'Hi, Grandma!', R, 'Your voice travels to her phone.'),
  'Items such as telephones use electrical energy. When you speak into the phone, your voice makes sounds.'),
P(25, 'e', 31, '25-telephone-energy.svg', 'Boxes: your voice, then electrical energy, then wires, then sound again.',
  'The sounds change to <b>electrical energy</b> that travels through wires. At the other phone, it changes <b>back to sound</b>.',
  L2(M, 'Sound, then electricity, then sound.', R, 'That is how a telephone works.'),
  'These sounds transform to electrical energy that can travel through wires. When the electrical energy reaches the phone on the other end, it changes back to sound.'),
# f: No Wires? No Problem! (p. 32)
P(26, 'f', 32, '26-walkie-talkies.webp', 'Two children in a backyard talk to each other on handheld two-way radios.',
  'A <b>two-way radio</b> works like a telephone, but with <b>no wires</b>.',
  L2(M, 'Come in, over!', R, 'No wires carry your voice this time.'),
  'When you use a two-way radio, you use it like a telephone, but there are no wires to carry the sound energy from one place to another. Many handheld two-way radios usually only work over short distances.'),
P(27, 'f', 32, '27-two-way-radio.svg', 'Two radios with a wave between them. Labels: sound energy from your voice, radio waves, back to sound energy.',
  'The radio changes the sound of your voice into <b>radio waves</b>. Another radio receives them and changes them back to sound.',
  L2(M, 'My voice becomes radio waves?', R, 'And then back to sound for your friend.'),
  'When you speak, the two-way radio changes the sound energy from your voice to radio waves. The waves, which are a signal, travel to another two-way radio that is nearby. That radio receives the waves, and the radio waves change back to sound energy.', core=True),
P(28, 'f', 32, '28-cell-phone-world.webp', 'A girl talks happily on a cell phone in her bedroom at night.',
  '<b>Cell phones</b> also change sound to radio waves. With a cell phone you can talk to someone on the other side of the world!',
  L2(M, 'I am talking to my aunt far away.', R, 'Cell phones use radio waves too.'),
  'Cell phones work in much the same way. They also change sound energy to radio waves. But with a cell phone, you can talk to someone on the other side of the world.'),
P(29, 'f', 32, '29-cell-phone-bounce.svg', 'Two phones on a curved Earth with a dashed path bouncing between points above.',
  'The radio waves <b>bounce from place to place</b> until they reach the person you are talking to.',
  L2(M, 'The waves bounce around the world.', R, 'Until they reach the other phone.'),
  'That is because the radio waves bounce from place to place until they reach the person you are talking to.'),
P(30, 'f', 32, '30-signals-transfer-patterns.svg', 'Boxes for gestures, symbols and codes point to a box saying a signal transfers a pattern.',
  'Gestures, symbols and codes all communicate messages. The <b>signal transfers a pattern</b>, often made of light waves or sound waves.',
  L2(M, 'It is all about patterns!', R, 'Patterns of light waves or sound waves.'),
  'Gestures, symbols, and codes all communicate messages across a distance. The signal transfers a pattern. Often, this pattern is made up of light waves or sound waves.', core=True),
]

sections = {'a': 'Codes and Signals (page 27)', 'b': 'Symbols Are Ways of Communicating', 'c': 'Codes Are Ways to Communicate', 'd': 'Signals Transfer Information',
            'e': 'Signals You Can Hear', 'f': 'No Wires? No Problem!'}

vocab = {
 'gesture': {'w': 'gesture', 'd': 'A gesture is a movement of a part of the body to communicate an idea or emotion.'},
 'symbol': {'w': 'symbol', 'd': 'A visual object or mark that stands for something else.'},
 'code': {'w': 'code', 'd': 'A pattern of symbols that can be used to communicate a message.'},
 'pattern': {'w': 'pattern', 'd': 'A regular or repeated way in which something occurs.'},
 'signal': {'w': 'signal', 'd': 'A symbol sent over a distance.'},
}

def MC(i, q, o, a, why, ev, pg, panel, sec=None):
    d = dict(id=f'mc-{i}', q=q, o=o, a=a, why=why, src='Practice', evidence=ev, pg=pg, panel=panel)
    if sec: d['sec'] = sec
    return d
def UT(key, q, o, why, ev, pg, panel, sec=None):
    d = dict(id=f'mc-ap12.1-{key}', q=q, o=o, a=0, why=why, src='Unit test', evidence=ev, pg=pg, panel=panel)
    if sec: d['sec'] = sec
    return d
mc_items = [
 MC(1, 'If you smile at a friend, what does your friend know?', ['That you are happy', 'That you are leaving', 'That you mean no', 'That you are cold'], 0,
    'If you smile at a friend, the friend knows that you are happy.', 'If you smile at a friend, the friend knows that you are happy.', 27, 1, 'a'),
 MC(2, 'What message do you communicate when you shake your head from side to side?', ['You communicate the message “no.”', 'You mean “yes.”', 'It means “goodbye.”', 'You are happy.'], 0,
    'If you shake your head from side to side, you communicate the message “no.”', 'If you shake your head from side to side, you communicate the message “no.”', 27, 2, 'a'),
 MC(3, 'What is a gesture?', ['A movement of a part of the body to communicate an idea or emotion', 'A letter in the alphabet', 'A loud sound from a foghorn', 'A flash of light'], 0,
    'A gesture is a movement of a part of the body to communicate an idea or emotion.', 'A gesture is a movement of a part of the body to communicate an idea or emotion.', 27, 4, 'a'),
 MC(4, 'Most gestures are made with what?', ['Your hands or your head', 'Your feet', 'A pencil', 'A radio'], 0,
    'Most gestures are made with your hands or your head.', 'Most gestures are made with your hands or your head.', 27, 4, 'a'),
 MC(5, 'What is a symbol?', ['A visible object or mark that stands for something else', 'A sound that cannot be heard', 'A kind of wire', 'A type of radio wave'], 0,
    'A symbol is a visible object or mark that stands for something else.', 'A symbol is a visible object or mark that stands for something else.', 28, 8, 'b'),
 MC(6, 'What is the alphabet?', ['A set of letters we use for written languages', 'A set of traffic lights', 'A pattern of foghorn sounds', 'A kind of telephone'], 0,
    'The alphabet is a set of letters we use for written languages.', 'The alphabet is a set of letters we use for written languages.', 28, 6, 'b'),
 MC(7, 'Because of written symbols, people can communicate over long distances and even over what?', ['Time', 'Water only', 'Nothing else', 'Music'], 0,
    'Because of written symbols, people can communicate over long distances and even over time.', 'Because of written symbols, people can communicate over long distances and even over time.', 28, 10, 'b'),
 MC(8, 'Thousands of years ago, how did some people communicate ideas?', ['With symbols carved into rock', 'With cell phones', 'With text messages', 'With two-way radios'], 0,
    'Thousands of years ago, some people used symbols carved into rock to communicate ideas.', 'Thousands of years ago, some people used symbols carved into rock to communicate ideas.', 28, 9),
 MC(9, 'What is a code?', ['A pattern of symbols', 'A single smile', 'A kind of rock', 'A loud noise'], 0,
    'A code is a pattern of symbols.', 'A code is a pattern of symbols.', 29, 11, 'c'),
 MC(10, 'What does Morse code use?', ['Patterns of dots and dashes', 'Pictures of animals', 'Colors of a traffic light', 'Flashes from a lighthouse'], 0,
    'Morse code uses patterns of dots and dashes that stand for letters and numbers.', 'Morse code uses patterns of dots and dashes that stand for letters and numbers.', 29, 13, 'c'),
 MC(11, 'Who invented Morse code?', ['Samuel Morse', 'A lighthouse keeper', 'A sailor', 'A traffic officer'], 0,
    'Morse code was invented by Samuel Morse in the 1830s.', 'Morse code was invented by Samuel Morse in the 1830s.', 29, 14, 'c'),
 MC(12, 'In Morse code, what is a “dot”?', ['One short click', 'A long flash of light', 'A loud foghorn blast', 'A wave of the hand'], 0,
    'A “dot” is one short click.', 'A “dot” is one short click.', 29, 15),
 MC(13, 'Through what could the clicking sounds of Morse code be sent?', ['Electrical wires', 'Glass windows', 'Paper', 'Rocks'], 0,
    'The sounds can be sent through electrical wires.', 'The sounds can be sent through electrical wires.', 29, 12),
 MC(14, 'What is a signal?', ['The way that a word, symbol, or code is sent over a distance', 'A picture carved in rock', 'A smile', 'A letter of the alphabet'], 0,
    'A signal is the way that a word, symbol, or code is sent over a distance.', 'A signal is the way that a word, symbol, or code is sent over a distance.', 30, 16, 'd'),
 MC(15, 'What is the source of the light waves from a lighthouse?', ['The lighthouse’s lamp', 'The sailors’ boat', 'The moon', 'The foghorn'], 0,
    'The lighthouse’s lamp is the source of the light waves.', 'The lighthouse’s lamp is the source of the light waves.', 30, 16),
 MC(16, 'How do sailors decode a lighthouse signal and find their exact location?', ['They look at a chart', 'They call the lighthouse', 'They count the waves', 'They follow a traffic light'], 0,
    'Sailors look at a chart to help them decode each signal and find out their exact location.', 'Sailors look at a chart to help them decode each signal and find out their exact location.', 30, 17, 'd'),
 MC(17, 'What do the colors of a traffic light let drivers know?', ['Whether they should stop, go, or begin to slow down', 'How fast sound travels', 'Where the nearest lighthouse is', 'What time it is'], 0,
    'These colors let drivers know whether they should stop, go, or begin to slow down.', 'These colors let drivers know whether they should stop, go, or begin to slow down.', 30, 20, 'd'),
 UT('lighthouse', 'A lighthouse’s flashing lamp sends its signal using which kind of wave?', ['Light waves', 'Sound waves', 'Radio waves', 'Water waves'],
    'The light from a lighthouse is a signal, sent as light waves.', 'The light from a lighthouse is a signal, sent as light waves, that keeps boats safe as they approach shore.', 30, 16),
 UT('traffic', 'A traffic signal uses which kind of wave?', ['Light waves', 'Sound waves', 'Radio waves', 'Water waves'],
    'A traffic light is a signal you can see. It flashes red, green, or yellow light.', 'Light waves are employed in communicating an idea. A traffic light is another kind of signal.', 30, 19),
 MC(18, 'Why does every lighthouse also have a foghorn?', ['So sailors can hear the signal when they can’t see the light', 'To make the lamp brighter', 'To stop the traffic', 'To send text messages'], 0,
    'During the day or on foggy nights, sailors can’t see the light, so every lighthouse also has a foghorn.', 'But what about during the day or on foggy nights when sailors can’t see the light? Every lighthouse also has a foghorn.', 31, 21, 'e'),
 MC(19, 'What does each foghorn make?', ['Its own unique pattern of sounds', 'The same sound as every other foghorn', 'A flashing light', 'Radio waves'], 0,
    'Each foghorn makes its own unique pattern of sounds.', 'Each foghorn makes its own unique pattern of sounds.', 31, 22, 'e'),
 MC(20, 'What is a telegraph?', ['A device that moves electrical signals from one place to another through wires', 'A kind of lighthouse', 'A gesture', 'A traffic light'], 0,
    'A telegraph is a device that moves electrical signals from one place to another through wires.', 'A telegraph is a device that moves electrical signals from one place to another through wires.', 31, 23, 'e'),
 UT('morse', 'Morse code keys send their message using which kind of wave?', ['Sound waves', 'Light waves', 'Water waves', 'No waves at all'],
    'The dots and dashes are translated into a pattern of long or short clicking sounds.', 'The dots and dashes are translated into a pattern of long or short clicking sounds.', 29, 12),
 MC(21, 'When you speak into a telephone, what do the sounds change into?', ['Electrical energy that can travel through wires', 'Light flashes', 'Rock carvings', 'Gestures'], 0,
    'These sounds transform to electrical energy that can travel through wires.', 'These sounds transform to electrical energy that can travel through wires.', 31, 25, 'e'),
 MC(22, 'When the electrical energy reaches the phone on the other end, what happens?', ['It changes back to sound', 'It turns into light', 'It stops completely', 'It becomes a symbol on a rock'], 0,
    'When the electrical energy reaches the phone on the other end, it changes back to sound.', 'When the electrical energy reaches the phone on the other end, it changes back to sound.', 31, 25),
 UT('radio', 'A two-way radio sends your voice using which kind of wave?', ['Radio waves', 'Light waves', 'Water waves', 'Sound only, through wires'],
    'When you speak, the two-way radio changes the sound energy from your voice to radio waves.', 'When you speak, the two-way radio changes the sound energy from your voice to radio waves.', 32, 27, 'f'),
 UT('cell', 'A cell phone sends your voice using which kind of wave?', ['Radio waves', 'Light waves', 'Water waves', 'Clicking sounds through wires'],
    'Cell phones also change sound energy to radio waves.', 'They also change sound energy to radio waves.', 32, 28, 'f'),
 MC(23, 'How is a two-way radio different from a telephone?', ['There are no wires to carry the sound energy', 'It only works with light', 'It uses rock carvings', 'It cannot carry voices'], 0,
    'You use a two-way radio like a telephone, but there are no wires to carry the sound energy from one place to another.', 'When you use a two-way radio, you use it like a telephone, but there are no wires to carry the sound energy from one place to another.', 32, 26, 'f'),
 MC(24, 'Why can a cell phone reach someone on the other side of the world?', ['The radio waves bounce from place to place until they reach the person', 'It is very loud', 'It uses a foghorn', 'It flashes a bright light'], 0,
    'The radio waves bounce from place to place until they reach the person you are talking to.', 'That is because the radio waves bounce from place to place until they reach the person you are talking to.', 32, 29, 'f'),
 MC(25, 'A signal transfers a pattern. Often, what is this pattern made up of?', ['Light waves or sound waves', 'Rocks', 'Paper', 'Smiles'], 0,
    'Often, this pattern is made up of light waves or sound waves.', 'Often, this pattern is made up of light waves or sound waves.', 32, 30),
]

def TF(i, stmt, val, why, ev, sec=None):
    m = dict(id=f'tf-{i}', evidence=ev)
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf_items = [
 TF(1, 'If you nod, your friend knows that you mean “no.”', False, 'A fib. A nod means “yes” (p. 27).', 'If you nod, your friend knows that you mean “yes.”', 'a'),
 TF(2, 'Waving your hand as you leave means “goodbye.”', True, 'Yes (p. 27).', 'If you wave your hand as you leave, your friend understands that it means “goodbye.”'),
 TF(3, 'Smiling, nodding, headshaking, and waving are gestures.', True, 'Yes. They are ways people communicate when they are together (p. 27).', 'Smiling, nodding, headshaking, and waving are gestures.'),
 TF(4, 'You have to be close to someone to communicate.', False, 'A fib. You don’t even have to be close to communicate (p. 28).', 'You don’t even have to be close to communicate.', 'b'),
 TF(5, 'Each letter in the alphabet is a symbol.', True, 'Yes. Letters are symbols that form words (p. 28).', 'Each letter in the alphabet is a symbol.', 'b'),
 TF(6, 'Codes can be patterns that you see or something that you hear.', True, 'Yes. Like letters, or the clicking sounds of Morse code (p. 29).', 'Codes can be patterns that you see, such as letters or numbers, or something that you hear, such as the clicking sounds of Morse code.', 'c'),
 TF(7, 'Morse code was invented by Samuel Morse in the 1830s.', True, 'Yes (p. 29).', 'Morse code was invented by Samuel Morse in the 1830s.'),
 TF(8, 'People used Morse code only after telephones were invented.', False, 'A fib. People used it before radio and telephones were invented (p. 29).', 'People used Morse code to communicate over long distances before radio communication and telephones were invented.', 'c'),
 TF(9, 'Every lighthouse uses the same pattern of flashes.', False, 'A fib. Every lighthouse uses a unique pattern of flashes (p. 30).', 'Every lighthouse uses a unique pattern of flashes.', 'd'),
 TF(10, 'Traffic lights help keep traffic flowing.', True, 'Yes. They also help drivers move safely (p. 30).', 'They also help keep traffic flowing.'),
 TF(11, 'A foghorn makes a loud sound that can be heard far from land.', True, 'Yes (p. 31).', 'A foghorn makes a loud sound that can be heard far from land.', 'e'),
 TF(12, 'Samuel Morse worked with other inventors to develop the telegraph in 1836.', True, 'Yes (p. 31).', 'Samuel Morse worked with other inventors to develop the telegraph in 1836.'),
 TF(13, 'Telephones use light energy to carry your voice through the wires.', False, 'A fib. Telephones use electrical energy (p. 31).', 'Items such as telephones use electrical energy.', 'e'),
 TF(14, 'A two-way radio changes the sound energy from your voice to radio waves.', True, 'Yes (p. 32).', 'When you speak, the two-way radio changes the sound energy from your voice to radio waves.', 'f'),
 TF(15, 'Many handheld two-way radios usually only work over short distances.', True, 'Yes. Some can send signals up to 50 miles (p. 32).', 'Many handheld two-way radios usually only work over short distances.', 'f'),
 TF(16, 'With a cell phone you can only talk to someone in the same room.', False, 'A fib. You can talk to someone on the other side of the world (p. 32).', 'But with a cell phone, you can talk to someone on the other side of the world.'),
 TF(17, 'A dash is a click followed by a pause the length of two more clicks.', True, 'Yes. A dot is one short click (p. 29).', 'A “dash” is a click followed by a pause the length of two more clicks.'),
 TF(18, 'Symbols represent ideas.', True, 'Yes (p. 28).', 'Symbols represent ideas.'),
 TF(19, 'The radio waves from a cell phone travel straight to the other person without bouncing.', False, 'A fib. The radio waves bounce from place to place (p. 32).', 'That is because the radio waves bounce from place to place until they reach the person you are talking to.'),
]

def TR(i, myth, who, o, why, ev, pg, panel, flip=False):
    o = o[::-1] if flip else o
    return dict(id=f'trap-{i}', myth=myth, q=f'{who} says, “{myth}” What does the book say?', o=o, a=(1 if flip else 0), why=why, src='Practice', evidence=ev, pg=pg, panel=panel)
traps = [
 TR(1, 'You can only communicate by talking.', 'Sam', ['Smiling, nodding, headshaking, and waving are gestures that communicate', 'Only talking can communicate'],
    'Gestures, symbols, codes and signals all communicate too.', 'Smiling, nodding, headshaking, and waving are gestures.', 27, 4),
 TR(2, 'A code has to be something you can see.', 'Ana', ['Codes can also be something that you hear, such as the clicking sounds of Morse code', 'Codes are only things you see'],
    'Codes can be patterns you see or patterns you hear.', 'Codes can be patterns that you see, such as letters or numbers, or something that you hear, such as the clicking sounds of Morse code.', 29, 11, True),
 TR(3, 'All lighthouses flash the same way.', 'Max', ['Every lighthouse uses a unique pattern of flashes', 'All lighthouses flash in the same pattern'],
    'Each lighthouse has its own pattern, so sailors can tell where they are.', 'Every lighthouse uses a unique pattern of flashes.', 30, 18),
 TR(4, 'A foghorn is useless because you can’t see it in fog.', 'Zoe', ['Sailors can listen to the foghorn signal and figure out their location', 'A foghorn cannot help in fog'],
    'The foghorn sends a sound signal, so sailors can hear it even when they can’t see the light.', 'Sailors can listen to the signal and figure out their location.', 31, 22, True),
 TR(5, 'A two-way radio needs wires, just like an old telephone.', 'Leo', ['There are no wires to carry the sound energy from one place to another', 'A two-way radio needs wires'],
    'A two-way radio changes your voice to radio waves; no wires are needed.', 'When you use a two-way radio, you use it like a telephone, but there are no wires to carry the sound energy from one place to another.', 32, 26),
 TR(6, 'A symbol has to be a letter.', 'Kim', ['A symbol is a visible object or mark that stands for something else', 'Only letters are symbols'],
    'Letters are symbols, but so are other marks, like symbols carved into rock.', 'A symbol is a visible object or mark that stands for something else.', 28, 8, True),
]

cause = [
 dict(id='cause-1', cause='You smile at a friend', effect='The friend knows that you are happy', evidence='If you smile at a friend, the friend knows that you are happy.'),
 dict(id='cause-2', cause='Sailors can’t see the light during the day or on foggy nights', effect='Every lighthouse also has a foghorn',
      evidence='But what about during the day or on foggy nights when sailors can’t see the light? Every lighthouse also has a foghorn.'),
 dict(id='cause-3', cause='You speak into a two-way radio', effect='It changes the sound energy from your voice to radio waves',
      evidence='When you speak, the two-way radio changes the sound energy from your voice to radio waves.'),
 dict(id='cause-4', cause='The electrical energy reaches the phone on the other end', effect='It changes back to sound',
      evidence='When the electrical energy reaches the phone on the other end, it changes back to sound.'),
]
RA = 'When you speak, the two-way radio changes the sound energy from your voice to radio waves.'
RB = 'The waves, which are a signal, travel to another two-way radio that is nearby.'
RC = 'That radio receives the waves, and the radio waves change back to sound energy.'
RD = 'Then your friend can hear your voice.'
order = dict(title='Put it in order: talking on a two-way radio', prompt='Tap the steps in the order the Reader tells them.', steps=[
 dict(id='o1', text='You speak into the two-way radio.', evidence=RA),
 dict(id='o2', text='The radio changes your voice to radio waves.', evidence=RA, after='o1'),
 dict(id='o3', text='The radio waves travel to another two-way radio nearby.', evidence=RB, after='o2'),
 dict(id='o4', text='That radio changes the waves back to sound energy.', evidence=RC, after='o3'),
 dict(id='o5', text='Your friend hears your voice.', evidence=RD, after='o4'),
])

deep = [
 dict(id='deep-1', level='why', q='Why does every lighthouse use its own unique pattern of flashes?',
      premises=[dict(text='Every lighthouse uses a unique pattern of flashes.', pg=30), dict(text='Sailors look at a chart to help them decode each signal and find out their exact location.', pg=30)],
      starter='Each lighthouse has its own pattern because...',
      look=[dict(point='Sailors recognize patterns as symbols or codes.', pg=30), dict(point='A chart helps them decode each signal.', pg=30), dict(point='That tells them their exact location.', pg=30)],
      talk='If two lighthouses flashed the same way, what problem might sailors have?'),
 dict(id='deep-2', level='compare', q='How are a lighthouse and a foghorn alike, and how are they different?',
      premises=[dict(text='A lighthouse projects a bright, flashing light out to sea.', pg=30), dict(text='A foghorn makes a loud sound that can be heard far from land.', pg=31)],
      starter='They are alike because... They are different because...',
      look=[dict(point='Both send a unique pattern that sailors use to find their location.', pg=31), dict(point='A lighthouse sends light waves.', pg=30), dict(point='A foghorn sends sound waves, which help when sailors can’t see the light.', pg=31)],
      talk='Which one would help more on a foggy night? Why?'),
 dict(id='deep-3', level='whatif', q='What if there were no written symbols? How might people share ideas over long distances and over time?',
      premises=[dict(text='Because of written symbols, people can communicate over long distances and even over time.', pg=28)],
      starter='Without written symbols, people might...',
      look=[dict(point='People might have to be close to communicate with gestures or speech.', pg=28), dict(point='Ideas might be lost over time.', pg=28), dict(point='They might use other codes, like sounds or flashes of light.', pg=29)],
      talk='Invent a simple code with a grown-up: a pattern of claps that means one word.'),
 dict(id='deep-4', level='judge', q='Which is the best way to send a message to a friend far away: a letter, a two-way radio, or a cell phone? Use facts from the book.',
      premises=[dict(text='The most familiar way you might know to do this is to use written words in a letter, an e-mail, or a text message.', pg=28), dict(text='Many handheld two-way radios usually only work over short distances.', pg=32), dict(text='But with a cell phone, you can talk to someone on the other side of the world.', pg=32)],
      starter='I think the best way is... because...',
      look=[dict(point='A letter uses written symbols.', pg=28), dict(point='Many handheld two-way radios usually only work over short distances.', pg=32), dict(point='A cell phone can reach the other side of the world.', pg=32)],
      talk='Which fact from the book is your best reason?'),
]

tryIt = [
 dict(id='try-1', sec='a', title='Talk without words', steps=['With a grown-up, take turns sending a message using only a gesture: a smile, a nod, a head shake, a wave.', 'The other person says what the message means.', 'Can you make up a new gesture?'],
      look='Smiling, nodding, headshaking, and waving are gestures.', evidence='Smiling, nodding, headshaking, and waving are gestures.', pg=27),
 dict(id='try-2', sec='c', title='Click a pattern', steps=['Tap a table: one short tap, then one tap followed by a pause as long as two more taps.', 'Make up a short pattern of short and long taps.', 'Ask a grown-up to tap your pattern back.'],
      look='A “dot” is one short click. A “dash” is a click followed by a pause the length of two more clicks.', evidence='A “dot” is one short click. A “dash” is a click followed by a pause the length of two more clicks.', pg=29),
 dict(id='try-3', sec='d', title='Flashlight signals', steps=['In a dark room, flash a flashlight in a pattern: for example, two quick flashes, then a pause.', 'Ask a grown-up to make a different pattern.', 'Can you tell whose pattern is whose?'],
      look='Every lighthouse uses a unique pattern of flashes.', evidence='Every lighthouse uses a unique pattern of flashes.', pg=30),
 dict(id='try-4', sec='e', title='Sound signals', steps=['Stand in another room from a grown-up.', 'Clap a pattern, for example clap-clap, pause, clap.', 'Can they clap it back exactly?'],
      look='This is an example of sound waves sent out in a pattern to communicate information.', evidence='This is an example of sound waves sent out in a pattern to communicate information.', pg=31),
]

probes = [
 dict(id='probe-1', ch=5, ask='What is the difference between a symbol and a code?', listenFor='A symbol is a visible object or mark that stands for something else. A code is a pattern of symbols.', commonWrong='Saying they are the same.', fix='Show the symbol and code diagrams.',
      evidence='A code is a pattern of symbols.', pg=29, panel=11),
 dict(id='probe-2', ch=5, ask='How does Morse code send a message?', listenFor='Patterns of dots and dashes stand for letters and numbers; they are sent as long or short clicking sounds, through electrical wires (by telegraph).', commonWrong='Only "dots and dashes", with no idea that they stand for letters.', fix='Do the click-a-pattern try-it.',
      evidence='Morse code uses patterns of dots and dashes that stand for letters and numbers.', pg=29, panel=13),
 dict(id='probe-3', ch=5, ask='How do sailors know where they are at night? And in fog?', listenFor='At night: each lighthouse has a unique pattern of flashes, decoded with a chart. In fog: each foghorn has a unique pattern of sounds.', commonWrong='Only mentioning the light.', fix='Show the lighthouse and foghorn panels.',
      evidence='Every lighthouse uses a unique pattern of flashes.', pg=30, panel=18),
 dict(id='probe-4', ch=5, ask='Match each to its wave: Morse code key, lighthouse, traffic light, two-way radio, cell phone.', listenFor='Morse code: sound waves. Lighthouse and traffic light: light waves. Two-way radio and cell phone: radio waves.', commonWrong='Saying a cell phone uses sound waves only.', fix='This is the Teacher Guide’s Activity Page 12.1; use the "Which wave" quiz items.',
      evidence='They also change sound energy to radio waves.', pg=32, panel=28),
 dict(id='probe-5', ch=5, ask='How is a two-way radio different from a telephone?', listenFor='A telephone sends electrical energy through wires; a two-way radio has no wires and changes your voice to radio waves.', commonWrong='"They are the same."', fix='Show the telephone and two-way radio diagrams.',
      evidence='When you use a two-way radio, you use it like a telephone, but there are no wires to carry the sound energy from one place to another.', pg=32, panel=26),
]

LESSON = dict(
 meta=dict(standard=2, pages='27 to 32', requireRefs=True, science=True, targets=dict(mc=28, tf=18, checkpoints=4)),
 sections=sections, panels=panels,
 bq=dict(question='What is a code?', placeholder='A code is...', boardTitle='The Big Question: four ideas', reasons=[
   ['Symbols stand for things', 'A symbol is a visible object or mark that stands for something else.', 8],
   ['A code is a pattern of symbols', 'Codes can be patterns you see, like letters, or hear, like Morse code clicks.', 11],
   ['Signals send codes far away', 'A signal is the way a word, symbol, or code is sent over a distance.', 16],
   ['Light, sound and radio carry them', 'Lighthouses flash light, foghorns send sound, and radios send radio waves.', 27]],
   summary='A code is a pattern of symbols that can be used to communicate a message. Signals send codes over a distance, often as patterns of light waves, sound waves or radio waves.'),
 vocab=vocab, cards=['gesture', 'symbol', 'code', 'pattern', 'signal'], matchWords=True,
 tf=dict(mode='fib', title='Fact or Fib', intro='Is it a fact or a fib? Decide, and the book will tell you.', items=tf_items),
 traps=traps,
 mc=dict(mode='boss', title='Boss quiz', intro=f'{len(mc_items)} questions about codes and signals.', items=mc_items),
 cause=cause, order=order, deep=deep, tryIt=tryIt, probes=probes,
 badge=dict(name='Code Breaker'),
)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(LESSON, indent=1, ensure_ascii=False) + ';\n')
print('wrote', os.path.relpath(OUT), len(panels), 'panels', len(mc_items), 'mc', len(tf_items), 'tf', len(traps), 'traps')
