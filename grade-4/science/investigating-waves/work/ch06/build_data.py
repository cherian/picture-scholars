#!/usr/bin/env python3
"""Authoring script for Chapter 6's data.js. Run: python3 -I build_data.py  (writes ../../ch06-using-signals/data.js).
Every `book` and `evidence` string is copied from work/ch06/sr.txt (Reader pp. 33-40); align.py checks that.
No letter-keyed official items: AP 14.1 is a drawing task (grown-up card)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'ch06-using-signals', 'data.js')

M, R = 'Mia', 'Ms. Reyes'
def b(who, text, x, y, w): return dict(who=who, text=text, x=x, y=y, w=w, notail=True)
L2 = lambda a, ta, bb, tb: [b(a, ta, 3, 4, 40), b(bb, tb, 54, 4, 43)]
_n = [0]
def P(sec, pg, img, alt, caption, bubbles, book, vocab=None, test=None, core=False):
    _n[0] += 1
    d = dict(n=_n[0], sec=sec, pg=pg, img=img, alt=alt, bubbles=bubbles, caption=caption, book=book)
    if vocab: d['vocab'] = vocab
    if test: d['test'] = test
    if core: d['core'] = True
    return d

panels = [
# a: Using Signals (p. 33)
P('a', 33, '01-car-radio.webp', 'A family sings along to the car radio on a sunny road trip.',
  'People listen to music on a <b>radio</b> in the car. How does the radio work?',
  L2(M, 'I love this song!', R, 'How does the music get into the car?'),
  'People listen to music on a radio when they ride in a car. Or they watch TV when at home. How do these devices work?', core=True),
P('a', 33, '02-family-tv.webp', 'A family watches television together on a sofa.',
  'A car radio and a TV both receive a signal that has been <b>broadcast</b>.',
  [b(M, 'The TV gets a signal too?', 3, 3, 46), b(R, 'Both receive a broadcast signal.', 3, 84, 46)],
  'Both a car radio and a TV receive a signal that has been broadcast.'),
P('a', 33, '03-broadcast-tower.webp', 'A tall broadcast tower with blinking red lights on a hill above a city at dusk.',
  '<b>To broadcast</b> means to transmit, or transfer, a signal in some form of a wave. Broadcast stations send signals to receivers in TVs and radios.',
  L2(M, 'That tower is a broadcast station?', R, 'It sends signals in the form of waves.'),
  'To broadcast means to transmit, or transfer, a signal in some form of a wave. Broadcast stations such as radio and television stations send signals in the form of waves to receivers in TVs and radios.', vocab=['transfer'], core=True),
P('a', 33, '04-broadcast.svg', 'A broadcast station sends waves to a radio and a TV, labeled receivers in TVs and radios.',
  'The signals carry <b>information</b>: symbols, pictures and sounds.',
  L2(M, 'Pictures and sounds travel as waves?', R, 'Signals carry information.'),
  'The signals transmit information such as symbols, pictures, and sounds, and often they do so in the form of waves.', vocab=['information']),
P('a', 33, '05-change-and-back.svg', 'Sounds or pictures, then a wave signal in a unique pattern, then sounds or pictures again.',
  'Broadcasting devices change sounds or pictures into wave signals with a <b>unique pattern</b>. The receiving device changes the signal <b>back</b>.',
  L2(M, 'It changes, then changes back.', R, 'Into a wave signal, and back again.'),
  'Broadcasting devices use technology to change sounds or pictures to signals in the form of waves. These wave signals are broadcast in a unique pattern. The pattern is sent as a wave signal from one device to another. That device transforms the wave signal back to sounds or pictures.', core=True),
# b: What Is Analog Information? (p. 34)
P('b', 34, '06-analog-wave.svg', 'A smooth, continuous blue wave. The words say analog: a continuous wave whose pattern varies as it travels.',
  'There are two ways to send information in a wave signal: <b>analog</b> and <b>digital</b>. Analog signals use a <b>continuous</b> flow of electrical energy.',
  L2(M, 'Analog is one smooth wave.', R, 'A continuous flow of energy.'),
  'There are two ways to send information in a wave signal. You can use analog signals or digital signals. Analog signals send information using a continuous flow of electrical energy.', vocab=['analog'], core=True),
P('b', 34, '07-phonograph.webp', 'An old record player with a black record spinning and the needle resting on it.',
  'An old-style <b>phonograph record</b> uses an analog signal.',
  L2(M, 'This is so old!', R, 'It uses an analog signal.'),
  'An old-style phonograph record uses an analog signal when the needle moves up and down on the record to create a flow of electrical energy.'),
P('b', 34, '08-phonograph-needle.svg', 'A record with a needle arm, and a wave labeled a flow of electrical energy.',
  'The needle moves up and down on the record to make a flow of electrical energy. That energy powers speakers, and we hear the recording.',
  L2(M, 'The needle moves up and down.', R, 'And that makes the sound we hear.'),
  'That energy powers speakers, and we hear the recording from the record.'),
P('b', 34, '09-towers-landscape.webp', 'Several broadcast towers spread across distant hills under a big sky.',
  'TV broadcasts once used analog signals. Most <b>radio broadcasts still do</b>. Broadcast towers send signals across large areas.',
  L2(M, 'Is my car radio analog?', R, 'Most radio broadcasts still are.'),
  'TV broadcasts once used analog signals to send and receive information in the form of radio waves through the atmosphere. Most radio broadcasts still do. Broadcast towers send the digital and analog signals across large areas.'),
# c: What Is Digital Information? (p. 35)
P('c', 35, '10-digit-means-number.svg', 'The digits 0 to 9 in boxes. The words say digit means number.',
  '<b>Digit</b> means number. Digital communication turns information into <b>number patterns</b>.',
  L2(M, 'Digital has digit in it!', R, 'And digit means number.'),
  'Digit means number. Digital communication turns information into number patterns.', core=True),
P('c', 35, '11-digital-bits.svg', 'A blocky signal that jumps between 0 and 1, labeled digital: separate bits, not continuous.',
  'Digital information is <b>not continuous</b>. It is broken into separate bits, often only the numbers <b>0 and 1</b>.',
  L2(M, 'It jumps instead of flowing.', R, 'Separate bits, not continuous.'),
  'An analog signal is always a continuous flow of information. Information sent by digital signals is not continuous—it is broken down into digits, or millions of individual bits of information. Digital signals exist in discrete bits and often only include the numbers 0 and 1.', vocab=['digital'], core=True),
P('c', 35, '12-on-off-switch.svg', 'Two switches: one on, labeled on: 1, and one off, labeled off: 0.',
  'Think of a digital signal as a <b>switch</b> being turned on and off. It can be sent with or without wires.',
  L2(M, 'On, off, on, off.', R, 'Like a switch.'),
  'Think of a digital signal as a switch being turned on and off. This code can be sent with or without wires.'),
P('c', 35, '13-letter-a.svg', 'Eight boxes reading 01000001 with an arrow to the letter A.',
  'In computers, <b>01000001</b> represents the letter A. It would take a lot of 0s and 1s to write your name! Digital signals can be recorded onto CDs, DVDs and Blu-ray discs.',
  L2(M, 'Eight digits for one letter!', R, 'Imagine writing your whole name.'),
  'In common computers, digital signals are coded in patterns. For example, 01000001 represents the letter A. It would take a lot of 0s and 1s to write your name on your paper using this code! Digital signals can be recorded onto CDs, DVDs, and Blu-ray™ discs.', core=True),
P('c', 35, '14-tablet-computer.webp', 'A tablet, a laptop and a cell phone on a table in a bright room.',
  'Tablets, computers and cell phones use <b>digital signals</b>.',
  L2(M, 'All of these use 0s and 1s?', R, 'They use digital signals.'),
  'With a digital signal, information can be sent anywhere. Tablets, computers, and cell phones use digital signals to send and receive information.'),
P('c', 35, '15-analog-vs-digital.svg', 'A smooth analog wave above a blocky digital signal. The words ask how they are similar and different.',
  'Look closely at the analog and digital signals. How are they <b>similar</b>? How are they <b>different</b>?',
  L2(M, 'One is smooth, one is jumpy.', R, 'Both carry information.'),
  'Look closely at the diagrams for digital and analog signals. How are they similar and different?'),
# d: Cell Phones (pp. 36-37)
P('d', 36, '16-text-message.webp', 'A girl sits on her bed typing a message on a cell phone.',
  'Imagine sending a text message. You type it and press send. What is really happening?',
  L2(M, 'Sending a message to my friend!', R, 'What happens after you press send?'),
  'Imagine using a phone to send a text message. You type the message and press send. Then your friend gets the message. But what is really happening?', core=True),
P('d', 36, '17-message-to-digits.svg', 'A phone with a message bubble and an arrow to a pattern of 0s and 1s.',
  'Cell phones use digital signals. Your phone turns your message into a <b>pattern of 0s and 1s</b>.',
  L2(M, 'My message becomes numbers?', R, 'A pattern of 0s and 1s.'),
  'Cell phones use digital signals to send messages. A cell phone turns your message into a digital pattern of 0s and 1s.', core=True),
P('d', 37, '18-cell-tower.webp', 'A tall cell phone tower with panel antennas beside a road.',
  'The phone sends the digital signal by <b>radio waves</b> to a cell phone tower.',
  L2(M, 'The tower catches my message?', R, 'By radio waves.'),
  'The cell phone then sends this digital signal by radio waves to a cell phone tower.'),
P('d', 37, '19-tower-relay.svg', 'A phone, two towers and another phone, linked by dashed lines. The words say the tower relays the signal.',
  'The tower passes the message on to <b>another tower</b> or directly to your friend\'s phone.',
  L2(M, 'Tower to tower!', R, 'Or straight to your friend\'s phone.'),
  'The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.'),
P('d', 37, '20-friend-receives.webp', 'A boy laughs at a message on his phone.',
  'Your friend\'s phone receives the code and changes the pattern of numbers <b>back into a text message</b>.',
  L2(M, 'He got it!', R, 'His phone changed the code back.'),
  'Your friend’s phone receives the code and changes the pattern of numbers back into a text message that your friend can see.', core=True),
P('d', 37, '21-digits-to-message.svg', 'A pattern of 0s and 1s with an arrow to a phone showing a message.',
  'The receiving phone changes the pattern back to a message.',
  L2(M, 'Numbers back to words.', R, 'That is the end of the trip.'),
  'The cell phone receiving the signal changes the pattern back to a message.'),
# e: GPS (pp. 38-39)
P('e', 38, '22-gps-hiking.webp', 'A girl and her father hike on a forest trail while he holds up a phone showing a map.',
  '<b>GPS</b> stands for Global Positioning System. It helps people find their location.',
  L2(M, 'Where are we on the map?', R, 'GPS can help you find your location.'),
  'GPS stands for Global Positioning System. You may have used a GPS device or app when traveling or playing a game. GPS can help people find their location or figure out where some other location is.', core=True),
P('e', 38, '23-three-satellites.svg', 'A phone on Earth with dashed lines to three satellites.',
  'GPS began as a tool for the <b>military</b>. Now it is used by people everywhere. A phone broadcasts radio waves to <b>three</b> different satellites.',
  L2(M, 'Three satellites at once?', R, 'Each one helps find where you are.'),
  'The system began as a tool for people in the military to know exactly where they were when in remote places. It is now used by people everywhere. A device such as a cell phone broadcasts a signal of radio waves to three different satellites.'),
P('e', 38, '24-different-distances.svg', 'A phone with arrows to three satellites at different distances.',
  'Each satellite is a <b>different distance</b> from the phone, so the radio waves take <b>different amounts of time</b> to go there and back.',
  L2(M, 'Each one takes a different time.', R, 'That data shows where the phone is.'),
  'Each satellite is a different distance from the phone. So it takes radio waves different amounts of time to travel from the phone to each satellite and back. That data can be used to figure out where the phone is located.', core=True),
P('e', 39, '25-gps-calculates.svg', 'Boxes: measures how long, then calculations, then your location.',
  'Your phone measures how long the waves took, then <b>calculates</b> your location. The signal is a simple one: a radio wave.',
  L2(M, 'My phone does math!', R, 'To find your location.'),
  'The satellites return the radio wave signals back to your cell phone. Your cell phone measures how long it took the waves to travel to and from the three satellites. It then performs calculations to determine your location. Notice that the signal is a simple one, a radio wave.'),
P('e', 39, '27-gps-fishing.webp', 'A family fishes at a calm lake with a phone showing a map pin on the dock.',
  'Want to find a fishing spot, or know how far it is to school? You can find out using GPS!',
  L2(M, 'GPS found our fishing spot!', R, 'You can find out using GPS.'),
  'Do you want to know where to find a fishing spot? You can find out using GPS!'),
# f: Fiber Optics (p. 40)
P('f', 40, '28-fiber-cable.svg', 'A cable with many thin glass fibers inside, with dots of light moving along them.',
  '<b>Fiber optics</b> sends information with <b>light waves</b> through a special cable full of thin, flexible <b>glass fibers</b>.',
  L2(M, 'Light inside a cable?', R, 'Along bundles of thin glass fibers.'),
  'Fiber optics is a process of transferring information via light waves using a special cable. Light travels in waves along bundles of thin, flexible glass fibers. The fibers are bundled inside the cable.', core=True),
P('f', 40, '29-fiber-bundle.webp', 'The cut end of a bundle of many thin glass fibers.',
  'If you have ever used <b>cable TV</b>, you have used fiber optics.',
  L2(M, 'So many thin fibers!', R, 'Light travels along them.'),
  'If you have ever used cable TV, you have used fiber optics.'),
P('f', 40, '30-fiber-steps.svg', 'Boxes: information, digital code, flashes of light, the receiver, your device.',
  'A transmitter changes information to <b>digital code</b>, then to <b>flashes of light</b>. A <b>receiver</b> at the other end changes the light back.',
  L2(M, 'Code, then light, then back.', R, 'So your device can understand it.'),
  'First, a transmitter changes information—such as a recording of a TV show—to digital code. The code is then transformed from numbers to flashes of light. The light waves enter one end of the cable. The cable is special. It allows the light to move freely through it without disrupting the wave pattern. The other end of the cable is attached to a receiver. The receiver receives the light waves and translates them back to an electronic digital signal.', core=True),
P('f', 40, '31-cable-tv.webp', 'A girl and her little brother watch a show on TV under a blanket.',
  'Finally, the signal becomes information your device understands. You can watch your favorite TV show!',
  L2(M, 'Our favorite show!', R, 'Carried by light waves.'),
  'Finally, the electronic signal is translated back to information the device can understand. You can then watch your favorite TV show!'),
]

sections = {'a': 'Using Signals (page 33)', 'b': 'What Is Analog Information?', 'c': 'What Is Digital Information?', 'd': 'Cell Phones Use Wave Signals to Transfer Information',
            'e': 'GPS Uses Wave Signals to Transfer Information', 'f': 'Fiber Optics Uses Wave Signals to Transfer Information'}

vocab = {
 'transfer': {'w': 'transfer', 'd': 'To move from one place to another.'},
 'information': {'w': 'information', 'd': 'Types of data such as pictures, sounds, and messages.'},
 'analog': {'w': 'analog', 'd': 'Describing signals sent as continuous waves.'},
 'digital': {'w': 'digital', 'd': 'Describing signals sent as separate bits and not continuous.'},
}

def MC(i, q, o, a, why, ev, pg, panel, sec=None):
    d = dict(id=f'mc-{i}', q=q, o=o, a=a, why=why, src='Practice', evidence=ev, pg=pg, panel=panel)
    if sec: d['sec'] = sec
    return d
mc_items = [
 MC(1, 'What does it mean to broadcast?', ['To transmit, or transfer, a signal in some form of a wave', 'To turn a light off', 'To write a letter', 'To carve a symbol in rock'], 0,
    'To broadcast means to transmit, or transfer, a signal in some form of a wave.', 'To broadcast means to transmit, or transfer, a signal in some form of a wave.', 33, 3, 'a'),
 MC(2, 'What do a car radio and a TV both receive?', ['A signal that has been broadcast', 'A letter in the mail', 'A pattern of foghorn sounds', 'Nothing at all'], 0,
    'Both a car radio and a TV receive a signal that has been broadcast.', 'Both a car radio and a TV receive a signal that has been broadcast.', 33, 2, 'a'),
 MC(3, 'Where do broadcast stations send their signals?', ['To receivers in TVs and radios', 'To rocks in the desert', 'Only to other stations', 'Into glass windows'], 0,
    'Broadcast stations send signals in the form of waves to receivers in TVs and radios.', 'Broadcast stations such as radio and television stations send signals in the form of waves to receivers in TVs and radios.', 33, 3, 'a'),
 MC(4, 'What happens to a wave signal when it reaches the receiving device?', ['The device transforms it back to sounds or pictures', 'It disappears', 'It turns into a rock', 'It becomes a gesture'], 0,
    'That device transforms the wave signal back to sounds or pictures.', 'That device transforms the wave signal back to sounds or pictures.', 33, 5, 'a'),
 MC(5, 'What are the two ways to send information in a wave signal?', ['Analog signals or digital signals', 'Letters or stamps', 'Smiles or waves', 'Rocks or paper'], 0,
    'You can use analog signals or digital signals.', 'You can use analog signals or digital signals.', 34, 6, 'b'),
 MC(6, 'How do analog signals send information?', ['Using a continuous flow of electrical energy', 'Using separate bits of 0 and 1', 'Using flashes of a lighthouse', 'Using carved symbols'], 0,
    'Analog signals send information using a continuous flow of electrical energy.', 'Analog signals send information using a continuous flow of electrical energy.', 34, 6, 'b'),
 MC(7, 'An old-style phonograph record makes a flow of electrical energy when what happens?', ['The needle moves up and down on the record', 'The record is put in water', 'A light flashes on it', 'Someone claps'], 0,
    'An old-style phonograph record uses an analog signal when the needle moves up and down on the record to create a flow of electrical energy.', 'An old-style phonograph record uses an analog signal when the needle moves up and down on the record to create a flow of electrical energy.', 34, 7, 'b'),
 MC(8, 'Which still mostly use analog signals?', ['Radio broadcasts', 'Text messages', 'Computers', 'Tablets'], 0,
    'TV broadcasts once used analog signals. Most radio broadcasts still do.', 'Most radio broadcasts still do.', 34, 9, 'b'),
 MC(9, 'What does digit mean?', ['Number', 'Letter', 'Sound', 'Color'], 0,
    'Digit means number.', 'Digit means number.', 35, 10, 'c'),
 MC(10, 'Digital signals often only include which numbers?', ['0 and 1', '5 and 6', '2 and 3', '7 and 9'], 0,
    'Digital signals exist in discrete bits and often only include the numbers 0 and 1.', 'Digital signals exist in discrete bits and often only include the numbers 0 and 1.', 35, 11, 'c'),
 MC(11, 'In common computers, what does 01000001 represent?', ['The letter A', 'The number 1', 'A picture of a cat', 'A sound'], 0,
    'For example, 01000001 represents the letter A.', 'For example, 01000001 represents the letter A.', 35, 13, 'c'),
 MC(12, 'You can think of a digital signal as what?', ['A switch being turned on and off', 'A continuous smooth wave', 'A ringing bell', 'A rock carving'], 0,
    'Think of a digital signal as a switch being turned on and off.', 'Think of a digital signal as a switch being turned on and off.', 35, 12, 'c'),
 MC(13, 'Which of these use digital signals to send and receive information?', ['Tablets, computers, and cell phones', 'Phonograph records', 'Lighthouses', 'Foghorns'], 0,
    'Tablets, computers, and cell phones use digital signals to send and receive information.', 'Tablets, computers, and cell phones use digital signals to send and receive information.', 35, 14),
 MC(14, 'Digital signals can be recorded onto which of these?', ['CDs, DVDs, and Blu-ray discs', 'Rocks', 'Leaves', 'Clouds'], 0,
    'Digital signals can be recorded onto CDs, DVDs, and Blu-ray discs.', 'Digital signals can be recorded onto CDs, DVDs, and Blu-ray™ discs.', 35, 13),
 MC(15, 'What does a cell phone turn your text message into?', ['A digital pattern of 0s and 1s', 'A loud foghorn sound', 'A smooth analog wave', 'A flash of a lighthouse'], 0,
    'A cell phone turns your message into a digital pattern of 0s and 1s.', 'A cell phone turns your message into a digital pattern of 0s and 1s.', 36, 17, 'd'),
 MC(16, 'How does a cell phone send the digital signal to a cell phone tower?', ['By radio waves', 'By sound waves through the air', 'By a wire to the tower', 'By flashes of light'], 0,
    'The cell phone then sends this digital signal by radio waves to a cell phone tower.', 'The cell phone then sends this digital signal by radio waves to a cell phone tower.', 37, 18, 'd'),
 MC(17, 'What does the cell phone tower do with the message?', ['Sends the signal to another tower or directly to your friend’s phone', 'Keeps it forever', 'Turns it into music', 'Prints it on paper'], 0,
    'The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.', 'The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.', 37, 19, 'd'),
 MC(18, 'What does your friend’s phone do with the code?', ['Changes the pattern of numbers back into a text message', 'Sends it back to you', 'Turns it into a picture of a tower', 'Deletes it'], 0,
    'Your friend’s phone receives the code and changes the pattern of numbers back into a text message that your friend can see.', 'Your friend’s phone receives the code and changes the pattern of numbers back into a text message that your friend can see.', 37, 20, 'd'),
 MC(19, 'What does GPS stand for?', ['Global Positioning System', 'Great Phone Signal', 'Glass Picture Screen', 'Green Path Sign'], 0,
    'GPS stands for Global Positioning System.', 'GPS stands for Global Positioning System.', 38, 22, 'e'),
 MC(20, 'GPS began as a tool for whom?', ['People in the military', 'Fishermen only', 'Lighthouse keepers', 'Musicians'], 0,
    'The system began as a tool for people in the military to know exactly where they were when in remote places.', 'The system began as a tool for people in the military to know exactly where they were when in remote places.', 38, 23, 'e'),
 MC(21, 'A phone using GPS broadcasts a signal of radio waves to how many satellites?', ['Three different satellites', 'Only the moon', 'Just one tower', 'A hundred phones'], 0,
    'A device such as a cell phone broadcasts a signal of radio waves to three different satellites.', 'A device such as a cell phone broadcasts a signal of radio waves to three different satellites.', 38, 23, 'e'),
 MC(22, 'Why do the radio waves take different amounts of time to reach each satellite and come back?', ['Each satellite is a different distance from the phone', 'Some satellites are asleep', 'The waves change color', 'The phone is too loud'], 0,
    'Each satellite is a different distance from the phone. So it takes radio waves different amounts of time to travel to each satellite and back.', 'Each satellite is a different distance from the phone.', 38, 24, 'e'),
 MC(23, 'How does your phone figure out your location with GPS?', ['It measures how long the waves took and performs calculations', 'It asks a friend', 'It reads a paper map', 'It listens for a foghorn'], 0,
    'Your cell phone measures how long it took the waves to travel to and from the three satellites. It then performs calculations to determine your location.', 'It then performs calculations to determine your location.', 39, 25),
 MC(24, 'What is fiber optics?', ['A process of transferring information via light waves using a special cable', 'A kind of radio tower', 'A way to record music on a phonograph', 'A type of satellite'], 0,
    'Fiber optics is a process of transferring information via light waves using a special cable.', 'Fiber optics is a process of transferring information via light waves using a special cable.', 40, 28, 'f'),
 MC(25, 'In a fiber optic cable, light travels along bundles of what?', ['Thin, flexible glass fibers', 'Thick metal pipes', 'Rubber bands', 'Wooden sticks'], 0,
    'Light travels in waves along bundles of thin, flexible glass fibers.', 'Light travels in waves along bundles of thin, flexible glass fibers.', 40, 28, 'f'),
 MC(26, 'In fiber optics, the code is transformed from numbers to what?', ['Flashes of light', 'Loud clicks', 'Carved symbols', 'Radio broadcasts'], 0,
    'The code is then transformed from numbers to flashes of light.', 'The code is then transformed from numbers to flashes of light.', 40, 30, 'f'),
 MC(27, 'What is at the other end of a fiber optic cable?', ['A receiver', 'A phonograph', 'A foghorn', 'A traffic light'], 0,
    'The other end of the cable is attached to a receiver.', 'The other end of the cable is attached to a receiver.', 40, 30, 'f'),
 MC(28, 'If you have ever used cable TV, what have you used?', ['Fiber optics', 'Morse code', 'A phonograph', 'A foghorn'], 0,
    'If you have ever used cable TV, you have used fiber optics.', 'If you have ever used cable TV, you have used fiber optics.', 40, 29),
]

def TF(i, stmt, val, why, ev, sec=None):
    m = dict(id=f'tf-{i}', evidence=ev)
    if sec: m['sec'] = sec
    return [stmt, val, why, m]
tf_items = [
 TF(1, 'Broadcasting devices change sounds or pictures to signals in the form of waves.', True, 'Yes (p. 33).', 'Broadcasting devices use technology to change sounds or pictures to signals in the form of waves.', 'a'),
 TF(2, 'Signals can transmit information such as symbols, pictures, and sounds.', True, 'Yes. Often in the form of waves (p. 33).', 'The signals transmit information such as symbols, pictures, and sounds, and often they do so in the form of waves.'),
 TF(3, 'An analog signal is always a continuous flow of information.', True, 'Yes (p. 35).', 'An analog signal is always a continuous flow of information.', 'b'),
 TF(4, 'TV broadcasts once used analog signals.', True, 'Yes, in the form of radio waves (p. 34).', 'TV broadcasts once used analog signals to send and receive information in the form of radio waves through the atmosphere.'),
 TF(5, 'Information sent by digital signals is continuous.', False, 'A fib. It is not continuous: it is broken into digits, or bits (p. 35).', 'Information sent by digital signals is not continuous—it is broken down into digits, or millions of individual bits of information.', 'c'),
 TF(6, 'A digital code can be sent with or without wires.', True, 'Yes (p. 35).', 'This code can be sent with or without wires.', 'c'),
 TF(7, 'It would take only one 0 to write your name in digital code.', False, 'A fib. It would take a lot of 0s and 1s (p. 35).', 'It would take a lot of 0s and 1s to write your name on your paper using this code!'),
 TF(8, 'Cell phones use digital signals to send messages.', True, 'Yes (p. 36).', 'Cell phones use digital signals to send messages.', 'd'),
 TF(9, 'A cell phone sends your message to the tower using sound waves.', False, 'A fib. It sends the digital signal by radio waves (p. 37).', 'The cell phone then sends this digital signal by radio waves to a cell phone tower.', 'd'),
 TF(10, 'GPS can help people find their location.', True, 'Yes, or figure out where some other location is (p. 38).', 'GPS can help people find their location or figure out where some other location is.', 'e'),
 TF(11, 'GPS is used only by people in the military today.', False, 'A fib. It began as a military tool, but it is now used by people everywhere (p. 38).', 'It is now used by people everywhere.', 'e'),
 TF(12, 'The satellites return the radio wave signals back to your cell phone.', True, 'Yes (p. 39).', 'The satellites return the radio wave signals back to your cell phone.'),
 TF(13, 'In GPS, the signal is a simple one, a radio wave.', True, 'Yes (p. 39).', 'Notice that the signal is a simple one, a radio wave.'),
 TF(14, 'In a fiber optic cable, light travels along thick metal wires.', False, 'A fib. It travels along bundles of thin, flexible glass fibers (p. 40).', 'Light travels in waves along bundles of thin, flexible glass fibers.', 'f'),
 TF(15, 'The special cable allows light to move freely without disrupting the wave pattern.', True, 'Yes (p. 40).', 'It allows the light to move freely through it without disrupting the wave pattern.', 'f'),
 TF(16, 'The receiver translates the light waves back to an electronic digital signal.', True, 'Yes (p. 40).', 'The receiver receives the light waves and translates them back to an electronic digital signal.'),
 TF(17, 'Broadcast towers send both digital and analog signals across large areas.', True, 'Yes (p. 34).', 'Broadcast towers send the digital and analog signals across large areas.'),
 TF(18, 'A phonograph record uses a digital signal.', False, 'A fib. An old-style phonograph record uses an analog signal (p. 34).', 'An old-style phonograph record uses an analog signal when the needle moves up and down on the record to create a flow of electrical energy.', 'b'),
 TF(19, 'With a digital signal, information can be sent anywhere.', True, 'Yes (p. 35).', 'With a digital signal, information can be sent anywhere.'),
]

def TR(i, myth, who, o, why, ev, pg, panel, flip=False):
    o = o[::-1] if flip else o
    return dict(id=f'trap-{i}', myth=myth, q=f'{who} says, “{myth}” What does the book say?', o=o, a=(1 if flip else 0), why=why, src='Practice', evidence=ev, pg=pg, panel=panel)
traps = [
 TR(1, 'Digital and analog are the same thing.', 'Sam', ['An analog signal is always a continuous flow of information', 'Digital and analog are exactly the same'],
    'Analog is a continuous wave. Digital is broken into separate bits, often 0s and 1s.', 'An analog signal is always a continuous flow of information.', 35, 15),
 TR(2, 'A text message flies straight to my friend with no help.', 'Ana', ['The cell phone tower passes the message on to another tower or directly to your friend’s cell phone', 'Messages need no towers at all'],
    'Your phone sends the signal by radio waves to a tower, which passes it on.', 'The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.', 37, 19, True),
 TR(3, 'GPS only uses one satellite.', 'Max', ['A cell phone broadcasts a signal of radio waves to three different satellites', 'GPS uses just one satellite'],
    'The phone uses three satellites at different distances to figure out where it is.', 'A device such as a cell phone broadcasts a signal of radio waves to three different satellites.', 38, 23),
 TR(4, 'Fiber optic cables carry electricity, not light.', 'Zoe', ['Fiber optics is a process of transferring information via light waves using a special cable', 'Fiber optic cables carry only electricity'],
    'Fiber optic cables carry light waves along thin glass fibers.', 'Fiber optics is a process of transferring information via light waves using a special cable.', 40, 28, True),
 TR(5, 'Digital signals can only be sent through wires.', 'Leo', ['This code can be sent with or without wires', 'Digital signals always need wires'],
    'A digital code can be sent with or without wires. Cell phones send it by radio waves.', 'This code can be sent with or without wires.', 35, 12),
 TR(6, 'All radio broadcasts are digital now.', 'Kim', ['Most radio broadcasts still use analog signals', 'Every radio broadcast is digital'],
    'TV broadcasts once used analog signals, and most radio broadcasts still do.', 'Most radio broadcasts still do.', 34, 9, True),
]

cause = [
 dict(id='cause-1', cause='The needle moves up and down on the record', effect='A flow of electrical energy', evidence='An old-style phonograph record uses an analog signal when the needle moves up and down on the record to create a flow of electrical energy.'),
 dict(id='cause-2', cause='Each satellite is a different distance from the phone', effect='The radio waves take different amounts of time',
      evidence='Each satellite is a different distance from the phone. So it takes radio waves different amounts of time to travel from the phone to each satellite and back.'),
 dict(id='cause-3', cause='The phone measures how long the waves took', effect='It performs calculations to determine your location',
      evidence='Your cell phone measures how long it took the waves to travel to and from the three satellites. It then performs calculations to determine your location.'),
 dict(id='cause-4', cause='The receiver receives the light waves', effect='It translates them back to an electronic digital signal',
      evidence='The receiver receives the light waves and translates them back to an electronic digital signal.'),
]
order = dict(title='Put it in order: a text message’s trip', prompt='Tap the steps in the order the Reader tells them.', steps=[
 dict(id='o1', text='You type the message and press send.', evidence='You type the message and press send.'),
 dict(id='o2', text='Your phone turns the message into a pattern of 0s and 1s.', evidence='A cell phone turns your message into a digital pattern of 0s and 1s.', after='o1'),
 dict(id='o3', text='The phone sends the signal by radio waves to a tower.', evidence='The cell phone then sends this digital signal by radio waves to a cell phone tower.', after='o2'),
 dict(id='o4', text='The tower passes it on to another tower or your friend’s phone.', evidence='The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.', after='o3'),
 dict(id='o5', text='Your friend’s phone changes the numbers back into a text message.', evidence='Your friend’s phone receives the code and changes the pattern of numbers back into a text message that your friend can see.', after='o4'),
])

deep = [
 dict(id='deep-1', level='why', q='Why does a GPS phone measure how long the radio waves take?',
      premises=[dict(text='A device such as a cell phone broadcasts a signal of radio waves to three different satellites.', pg=38), dict(text='Each satellite is a different distance from the phone.', pg=38)],
      starter='The phone measures the time because...',
      look=[dict(point='Each satellite is a different distance from the phone.', pg=38), dict(point='The waves take different amounts of time to go there and back.', pg=38), dict(point='The phone uses those times to calculate its location.', pg=39)],
      talk='Explain to a grown-up how your phone knows where you are.'),
 dict(id='deep-2', level='compare', q='How are analog and digital signals alike, and how are they different?',
      premises=[dict(text='An analog signal is always a continuous flow of information.', pg=35), dict(text='Digital signals exist in discrete bits and often only include the numbers 0 and 1.', pg=35)],
      starter='They are alike because... They are different because...',
      look=[dict(point='Both are ways to send information in a wave signal.', pg=34), dict(point='Analog is a continuous flow.', pg=35), dict(point='Digital is separate bits, often 0s and 1s.', pg=35)],
      talk='Draw one of each and point out the difference.'),
 dict(id='deep-3', level='whatif', q='What if a fiber optic cable disrupted the light’s wave pattern? What might happen to your TV show?',
      premises=[dict(text='It allows the light to move freely through it without disrupting the wave pattern.', pg=40), dict(text='Finally, the electronic signal is translated back to information the device can understand.', pg=40)],
      starter='If the pattern were disrupted, my TV show might...',
      look=[dict(point='The receiver might not be able to translate the light waves back correctly.', pg=40), dict(point='The device might not understand the information.', pg=40), dict(point='The cable is special because it keeps the pattern.', pg=40)],
      talk='Why does keeping the pattern matter in every signal?'),
 dict(id='deep-4', level='judge', q='Which invention in this chapter do you think is the most useful: cell phones, GPS, or fiber optics? Use facts from the book.',
      premises=[dict(text='Cell phones use digital signals to send messages.', pg=36), dict(text='GPS can help people find their location or figure out where some other location is.', pg=38), dict(text='If you have ever used cable TV, you have used fiber optics.', pg=40)],
      starter='I think ... is most useful because...',
      look=[dict(point='Cell phones send messages to friends.', pg=36), dict(point='GPS helps people find their location.', pg=38), dict(point='Fiber optics carries information with light, like cable TV.', pg=40)],
      talk='Which fact from the book is your best reason?'),
]

tryIt = [
 dict(id='try-1', sec='c', title='Light switch code', steps=['With a grown-up, agree that light on means 1 and light off means 0.', 'Flash the light in a pattern, like on, off, on, on.', 'Can the grown-up write down your pattern of 0s and 1s?'],
      look='Think of a digital signal as a switch being turned on and off.', evidence='Think of a digital signal as a switch being turned on and off.', pg=35),
 dict(id='try-2', sec='d', title='Pass the message', steps=['Stand in a line with family members.', 'Whisper a message to the first person, who passes it on, like a tower relaying it.', 'Does the last person get the same message?'],
      look='The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.', evidence='The cell phone tower passes the message on by sending the signal to another tower or directly to your friend’s cell phone.', pg=37),
 dict(id='try-3', sec='e', title='Find it with GPS', steps=['Ask a grown-up to open a map app on a phone.', 'Find the dot that shows where you are.', 'Ask the app how far it is to your school.'],
      look='GPS can help people find their location or figure out where some other location is.', evidence='GPS can help people find their location or figure out where some other location is.', pg=38),
]

probes = [
 dict(id='probe-1', ch=6, ask='What is the difference between an analog signal and a digital signal?', listenFor='Analog: a continuous flow (a smooth wave). Digital: separate bits, often only 0 and 1.', commonWrong='"Digital is newer" with no description.', fix='Show the analog vs. digital diagram.',
      evidence='An analog signal is always a continuous flow of information.', pg=35, panel=15),
 dict(id='probe-2', ch=6, ask='Tell me the steps a text message takes from your phone to your friend.', listenFor='Message to 0s and 1s, sent by radio waves to a tower, passed to another tower or the friend’s phone, changed back to a message.', commonWrong='Leaving out the tower.', fix='Play the order game together.',
      evidence='The cell phone then sends this digital signal by radio waves to a cell phone tower.', pg=37, panel=18),
 dict(id='probe-3', ch=6, ask='How does GPS find where you are?', listenFor='The phone sends radio waves to three satellites at different distances; it measures how long the waves take there and back and calculates its location.', commonWrong='"A satellite takes a picture of you."', fix='Show the satellites diagrams.',
      evidence='Your cell phone measures how long it took the waves to travel to and from the three satellites.', pg=39, panel=25),
 dict(id='probe-4', ch=6, ask='How does a fiber optic cable carry a TV show?', listenFor='Information to digital code, to flashes of light, through glass fibers, to a receiver, back to information.', commonWrong='"Electricity goes through the cable."', fix='Show the fiber steps diagram.',
      evidence='The code is then transformed from numbers to flashes of light.', pg=40, panel=30),
]

FN = {int(p['img'][:2]): p['n'] for p in panels}          # picture-file number -> panel number (file 26 does not exist)
for it in mc_items + traps + probes: it['panel'] = FN[it['panel']]
_bq_fix = lambda rs: [[a, b_, FN[c]] for a, b_, c in rs]
LESSON = dict(
 meta=dict(standard=2, pages='33 to 40', requireRefs=True, science=True, targets=dict(mc=28, tf=18, checkpoints=4)),
 sections=sections, panels=panels,
 bq=dict(question='How are waves used to send signals?', placeholder='Waves carry...', boardTitle='The Big Question: four ways', reasons=_bq_fix([
   ['Broadcasting', 'Stations send signals as waves to receivers in radios and TVs.', 3],
   ['Analog and digital', 'Signals are a continuous wave, or separate bits of 0s and 1s.', 15],
   ['Cell phones and GPS', 'Phones send digital signals by radio waves to towers; GPS sends radio waves to three satellites.', 18],
   ['Fiber optics', 'Code becomes flashes of light that travel along glass fibers.', 28]]),
   summary='Waves carry signals from one device to another. Broadcast stations send radio and TV signals, phones send digital patterns, often of 0s and 1s, by radio waves, GPS measures how long radio waves take to reach satellites and come back, and fiber optics sends flashes of light through glass fibers.'),
 vocab=vocab, cards=['transfer', 'information', 'analog', 'digital'], matchWords=True,
 tf=dict(mode='fib', title='Fact or Fib', intro='Is it a fact or a fib? Decide, and the book will tell you.', items=tf_items),
 traps=traps,
 mc=dict(mode='boss', title='Boss quiz', intro=f'{len(mc_items)} questions about using signals.', items=mc_items),
 cause=cause, order=order, deep=deep, tryIt=tryIt, probes=probes,
 badge=dict(name='Signal Master'),
)
open(OUT, 'w', encoding='utf-8').write('window.LESSON = ' + json.dumps(LESSON, indent=1, ensure_ascii=False) + ';\n')
print('wrote', os.path.relpath(OUT), len(panels), 'panels', len(mc_items), 'mc', len(tf_items), 'tf', len(traps), 'traps')
