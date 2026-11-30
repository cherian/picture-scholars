# Chapter 15 independent content / scene review

Read-only review of all 32 current panel captions, alt text, bubbles, book passages and scene prompts against the full Reader, printed pp.192–200. No Ch15 edits, checkers, external review calls or image generation.

Reviewed snapshots:
- `work/ch15/build_data.py`: SHA256 `4ea746d6316a08a0e44eedaa7694b072d481bb917ce4b020073f3bf3047fa31a`
- `ch15-bishop-dined/data.js`: SHA256 `7aa059177975707ff082e49fc6e2f92be5457708b2d66bd761a7b3d9989f59ed`

The previously reported parent fixes are present: disguise scope is confined to Robin’s roadside group rather than John/Stutely; P8 says right to take deer; the shepherd citation spans pp.193–194.

## Remaining findings

1. **Alt text describes actions that the image prompts deliberately omit. Likelihood 5 / impact 2.** `build_data.py:22` assigns `alt=caption` to every panel. The clearest contradiction is P31, lines182–186: its image shows only Allan playing the harp, while its alt text describes Little John seizing the Bishop, the forced dance, the laughing band, and the Bishop sinking down. P7’s alt includes preparing deer although its prompt crops out the entire cooking party; P21’s alt describes dragging and venison on the horse while the prompt crops out hands, legs, and cargo. This misrepresents the selected picture for a reader using image descriptions. Keep the fuller narrative captions, but supply image-specific alt text, especially for deliberately cropped or non-graphic views. For P31, for example: “Allan-a-Dale plays his harp in the woodland clearing.”

2. **P28 invents the Bishop getting up and joining Little John at the saddlebags. Likelihood 3 / impact 2.** `build_data.py:170` explicitly makes the Bishop stand by the horse watching and speaking to John, directly after P27 shows him seated with Robin. Reader p.198 has the Bishop protesting to the group about the gold while John “had already gone to the saddlebags”; John then returns with the gold. The text gives no move by the Bishop to the horse. Keep the Bishop seated at his dinner place in the distant background, or focus on John alone and treat the Bishop’s protest as coming from outside that view. That preserves the established seating and John’s departure/return.

3. **The disguise paragraph introduces absent people into tightly cropped scenes. Likelihood 4 / impact 2.** The shared `DISGUISE` string always describes Robin and his six roadside companions even when the base scene says only one person is visible. P22 is explicitly Much alone but receives Robin’s full description and references all six companions; P6 is Robin alone but receives the six-man description. This conflicts with the per-scene cast restrictions and gives the generator affirmative descriptions of people who must be absent. The John/Stutely exemption fixed their clothing, but not this separate extra-person prompt risk. A minimal fix is for `P()` to append only the clothing override for `{ROBIN}`, `{WILL}`, or `{MUCH}` tokens actually present in its scene; remove the shared cast-enumerating paragraph. P5 should explicitly keep its four unnamed companions ragged and dirty. This is a prompt correction before generation, not a request to change the chapter cast.

## Other review results

- All 32 narrative captions preserve Reader order and the main causal sequence. The grade4 wording is clear, and the money is correctly the same four hundred gold pieces Robin lent Sir Richard.
- The shepherd party is Robin plus six, while the arriving Bishop has ten men-at-arms; cropping smaller groups is explicitly identified in the prompts.
- Robin’s dirt/cap/cloak continue through the day; John and Stutely remain undisguised. The Bishop’s cloak moves beneath the coins and stays off in the final prompts.
- The non-graphic image choices preserve coercion in the narrative rather than rewriting the Bishop’s treatment as voluntary. The moral discussion accepts supported opinions.
- P31’s use of Allan and the harp is supported by Robin’s instruction “Strike up the harp, Allan!” on p.199. P32 preserves the backward seat and direction correctly.
- No other material remaining content or continuity finding beyond the three above. No deferred rare-case finding. Actual image conformity remains unverified until generation and inspection.
