# Chapter 2 picture review

Pilot 01-new-friend first candidate rejected: correct two figures and period merchant vessel, but model added London Bridge and a later St Paul's-style cathedral dome. Background architecture not stated in scene. `images.py redo` fix demands only open water and sky behind the quay and single ship; archived original retained in rejected/.

All commands use IMAGE_PROVIDER=codex, timeout shim in work/bin, TMPDIR=work/tmp. No accepted image will be overwritten.

Pilot 01 second candidate accepted: exactly two people, clean-shaven young Crusoe and older bearded captain, one wooden merchant ship, open sea/sky background, edge-to-edge watercolor and ink, no frame or text. Rest launched with streams=3.

First batch reviewed 02-07: 02/03 accepted (two named people aboard successful Guinea voyage; tropical coast permitted by voyage setting), 07 accepted (two people, dignified, North African courtyard, no harm). Rejected 04: full Crusoe on tropical shore with gold, contradicts intended close-up of returned trading gold; fix requires hands and plain shipboard surface only. Rejected 05: tropical island quay for England departure; fix England1650s, plain quay/ship/water, no palms/island. Rejected 06: unrequested Crusoe and Indigenous adult watching ships from shore (Friday-style reference leak); fix ONLY two distant ships at sea, no people/land/trees. All marked redo through lifecycle; originals will be archived on regeneration. Border detector says all five candidates clean; defects were content, not frames.

Accepted 08 garden (one young Crusoe, house and garden); 09 cabin work (one person tidying ship cabin; border detector right-line flag is the pictured wall/window beam, not a drawn frame); 10 two-years (one person alone by African shore, no boat/extra people); 11 fog (exactly captain, Crusoe and young sailor in open boat with no cabin yet); 12 unoccupied longboat (one mast, low central cabin); 13 supplies (one person, low-cabin longboat, exactly THREE muskets visible, no extra vessel). Rejected 14 first candidate: captain and Crusoe stood ashore, while book and prompt put captain aboard. Fix requires both inside hull, close deck view.

Accepted 15 (exactly young Crusoe, adult Moor and boy Xury aboard low-cabin longboat leaving Sallee), 16 (three aboard, Xury at stern tiller), 17 (calm-water swimmer toward shore, two tiny named figures in distant boat, no threat/weapon/struggle close-up). Roles, counts and safety checked visually.

Accepted 18 (Crusoe and Xury talking calmly, no threat shown); 19 (two aboard, Crusoe at stern tiller, heading outward); 20 (same two in longboat at dusk along shore). No frames/text/extra people, low central cabins and one mast.

Accepted 21 two traveling in boat, 22 two inspecting a small amount of food, 23 exactly three dignified/modestly wrapped African adults ashore and two visitors in boat with food-request gesture, 25 two distant beasts (one visibly leopard, other indistinct) with no people/harm. No frames/text/extra boats. Shore people's dignity and modest clothing checked.

Accepted 27 exchange: three modestly wrapped adults offer clean rolled leopard skin/corn to two visitors in boat, no carcass; 28 Cape Verde: two aboard looking at headland, no extra ships. Rejected 24: adults stood beside food rather than well back as book/prompt; fix puts them thirty paces inland and food alone on foreground beach. Rejected 26: Crusoe/Xury stood ashore beside the three adults rather than offshore in boat after shot; fix enforces two in boat, three ashore, clear water gap, no animal/harm. No violence/gore in either original; placement was defect.

Accepted 29 Xury pointing at single distant Portuguese merchant ship; 30 low-cabin boat approaches single merchant ship with sails reduced; 31 three aboard Portuguese deck (young Crusoe, boy Xury, Scottish seaman). No additional people, lettered flags/text or frame.

Accepted 32 captain/Crusoe speaking with no money exchange; 33 three serious figures including dignified Xury, no handshake/celebration; 34 Xury beside captain, Crusoe apart, no written document, no celebration or chains. All role/count/safety checks passed. First batch completed without network/provider errors. Six content redos launched explicitly; accepted originals never regenerated.

Redo 04 accepted: close view of hands/linen sleeves, waistcoat edge and small pile of gold dust on wood; no island, full castaway or gold-mining implication.

Redos 05/06/14/24 accepted: 05 now plain English quay, one person boarding one ship and water/sky only; 06 exactly two ships on open sea and no people/land; 14 both captain and Crusoe physically aboard beside low central cabin; 24 food alone on foreground beach, THREE African adults far back inland and TWO visitors still offshore. All edge-to-edge, no frame/text.

Redo 26 accepted: THREE adults in modest wraps ashore, Crusoe and Xury physically in boat offshore separated by clear water, musket low across Crusoe's lap, no animal/blood/injury/smoke. All34 pictures now accepted. Total7 rejected candidates (pilot01 plus04/05/06/14/24/26 first attempts), all originals archived. No deframing required; 09 border-line flag was an architectural beam, checked visually.

## Layout and verification
Built page with all34 accepted pictures. Generated/inspected all34 panel composites at1280 and740 light. Moved only bubble coordinates02/10 to right sky,14 to narrow center gap between heads,33 to right sky. All faces and testable objects clear; no content changed. Fresh composites are sheet-1280-1..9.png and sheet-740-1..9.png.

Final checks: ALIGN PASSED; qa-check exits0 with inherited legacy skip (strict in-memory required-policy check also passed earlier:10 questions,8 evidence sentences); codex-review check REVIEW OK after picture fixes and after coordinate moves; qa.js QA PASSED for all8 width/theme combinations; study.js run1 failed only documented initial two nav assertions, rerun2 STUDY CHECK PASSED with no other failures. No further reruns needed. Final lifecycle: accepted=34 of34.

Root owns ready.py, unit navigation rebuilds, commits and checkpoints. No ready/commit/shared-file edits made by this subagent.
