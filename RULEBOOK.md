# English pronunciation rules

[Edit the rules](openpron/rules.tsv) or [add a contrast example](CONTRIBUTING.md).
Run `python3 -m tools.rulebook > RULEBOOK.md` to refresh this view.

Each rule selects a meaning. The dialect selects its sounds.
Read a space as a choice between patterns. An underscore connects consecutive tokens.
The symbol `@` marks the word under consideration. A dollar sign refers to a token group.

A frame takes priority over a neighboring token. A neighboring token takes priority over a clause cue.
A cue from the previous or following sentence has the lowest priority.
The resolver leaves tied readings open. A single dictionary reading needs no context.

Each example links to a regression test. Bold type marks its target.

## Token groups

- `$be` includes am is are was were be been being.
- `$have` includes have has had i've we've they've you've.
- `$modal` includes can could may might must should shall will would cannot can't couldn't won't wouldn't shouldn't mustn't.
- `$do` includes did do does don't didn't doesn't.
- `$adverb` includes not still often never already always just widely frequently usually regularly commonly rarely generally recently seldom sometimes also.
- `$broadcast` includes broadcast stream show event concert feed server demo performance album recording.
- `$determiner` includes the a an this that every each our your his her their my.
- `$subject` includes i you we they.
- `$singular` includes he she it.
- `$resident` includes people families birds foxes children residents students workers animals.
- `$place` includes in on near with outside.
- `$frequency` includes now still currently usually normally.

## attribute

**Property** (`noun`) · US /ˈætɹəbjuːt/ · GB /ˈætɹɪbjuːt/

- Add an **attribute** here. [Test](examples/contrast.jsonl#L81)<br>
  left · `$determiner` · `attribute.noun.determiner`
- The XML **attribute** identifies a section. [Test](examples/contrast.jsonl#L94)<br>
  left · `html xml data` · `attribute.noun.technical`

**Assign a cause** (`verb`) · US /əˈtɹɪbjuːt/ · GB /əˈtɹɪbjuːt/

- I **attribute** it to luck. [Test](examples/contrast.jsonl#L82)<br>
  left · `$modal $subject please to` · `attribute.verb.action`

## bass

**Fish** (`fish`) · US /bæs/ · GB /bæs/

- A striped **bass** surfaced. [Test](examples/contrast.jsonl#L28)<br>
  left · `striped largemouth smallmouth sea` · `bass.fish.species`
- We were fishing. I saw the **bass**. [Test](examples/contrast.jsonl#L30)<br>
  adjacent · `fishing angler anglers lake pond caught aquarium` · `bass.fish.water`

**Low pitch** (`music`) · US /beɪs/ · GB /beɪs/

- They need a **bass** player. [Test](examples/contrast.jsonl#L29)<br>
  right · `guitar player line drum clef solo` · `bass.music.instrument`
- He played **bass** for three bands. [Test](examples/contrast.jsonl#L95)<br>
  left · `plays played playing double electric` · `bass.music.play`
- The band began to play. I saw the **bass**. [Test](examples/contrast.jsonl#L31)<br>
  adjacent · `orchestra band rehearsal concert musician` · `bass.music.sound`

## bow

**Bend forward or front of a ship** (`bend`) · US /baʊ/ · GB /baʊ/

- Take a **bow**. [Test](examples/contrast.jsonl#L37)<br>
  left · `take_a took_a please must` · `bow.bend.gesture`
- The cast will **bow** before leaving. [Test](examples/contrast.jsonl#L97)<br>
  right · `down before` · `bow.bend.direction`
- The applause went on. She held the **bow**. [Test](examples/contrast.jsonl#L39)<br>
  adjacent · `applause curtain ship sailor` · `bow.bend.context`
- A wave hit the **bow** of the ship. [Test](examples/contrast.jsonl#L98)<br>
  right · `of_the_ship of_the_ferry of_the_boat` · `bow.bend.ship`

**Curved weapon or knot** (`arch`) · US /boʊ/ · GB /bəʊ/

- He wore a **bow** tie. [Test](examples/contrast.jsonl#L36)<br>
  right · `tie arrow string` · `bow.arch.knot`
- I strung my hunting **bow**. [Test](examples/contrast.jsonl#L96)<br>
  left · `longbow hunting wooden` · `bow.arch.weapon`
- The archer stood still. She held the **bow**. [Test](examples/contrast.jsonl#L38)<br>
  adjacent · `archer archery quiver ribbon arrows` · `bow.arch.context`

## cache

**Temporary storage** (`storage`) · US /kæʃ/ · GB /kæʃ/


## close

**Near** (`near`) · US /kloʊs/ · GB /kləʊs/

- The shop is **close** to home. [Test](examples/contrast.jsonl#L60)<br>
  right · `to by friend friends relative relatives call` · `close.near.distance`
- We are **close** enough to walk. [Test](examples/contrast.jsonl#L144)<br>
  right · `enough together proximity attention` · `close.near.measure`

**Shut or end** (`shut`) · US /kloʊz/ · GB /kləʊz/

- Please **close** the gate. [Test](examples/contrast.jsonl#L61)<br>
  left · `please must will should can could` · `close.shut.action`
- Please **close** the gate. [Test](examples/contrast.jsonl#L61)<br>
  right · `the this your all` · `close.shut.target`
- **Close** both tabs before the update. [Test](examples/contrast.jsonl#L145)<br>
  right · `both_tabs all_tabs any_open` · `close.shut.command`

## console

**Control panel** (`noun`) · US /ˈkɑnsoʊl/ · GB /ˈkɒnsəʊl/

- Switch on the **console** now. [Test](examples/contrast.jsonl#L99)<br>
  left · `$determiner` · `console.noun.determiner`
- Check the debug **console**. [Test](examples/contrast.jsonl#L75)<br>
  left · `debug game serial browser developer` · `console.noun.technical`

**Comfort** (`verb`) · US /kənˈsoʊl/ · GB /kənˈsəʊl/

- We tried to **console** him. [Test](examples/contrast.jsonl#L76)<br>
  left · `$modal $subject please to` · `console.verb.action`

## content

**Information or substance** (`material`) · US /ˈkɑntɛnt/ · GB /ˈkɒntent/

- A class for **content** creators begins soon. [Test](examples/contrast.jsonl#L100)<br>
  right · `creators creator management type types` · `content.material.subject`
- The **content** changed. [Test](examples/contrast.jsonl#L64)<br>
  left · `the this its digital written` · `content.material.article`

**Satisfied** (`satisfied`) · US /kənˈtɛnt/ · GB /kənˈtɛnt/

- I'm **content** with the outcome. [Test](examples/contrast.jsonl#L65)<br>
  right · `with` · `content.satisfied.state`

## contract

**Agreement** (`noun`) · US /ˈkɑntɹækt/ · GB /ˈkɒntɹækt/

- The **contract** defines each endpoint. [Test](examples/contrast.jsonl#L83)<br>
  left · `$determiner` · `contract.noun.determiner`

**Shrink or enter an agreement** (`verb`) · US /kənˈtɹækt/ · GB /kənˈtɹækt/

- The muscles will **contract**. [Test](examples/contrast.jsonl#L84)<br>
  left · `$modal $subject please to` · `contract.verb.action`

## daemon

**Background service** (`service`) · US /ˈdiːmən/ · GB /ˈdiːmən/


## dove

**Bird** (`bird`) · US /dʌv/ · GB /dʌv/

- A white **dove** landed. [Test](examples/contrast.jsonl#L46)<br>
  left · `white mourning turtle` · `dove.bird.kind`
- The **dove** flew over our fence. [Test](examples/contrast.jsonl#L101)<br>
  right · `flew cooed` · `dove.bird.flight`

**Past tense of dive** (`dived`) · US /doʊv/ · GB /dəʊv/

- He **dove** into the pool. [Test](examples/contrast.jsonl#L47)<br>
  right · `into under underwater` · `dove.dived.motion`

## export

**Outgoing goods or data** (`noun`) · US /ˈɛkspɔɹt/ · GB /ˈekspɔːt/

- The **export** is complete. [Test](examples/contrast.jsonl#L79)<br>
  left · `$determiner` · `export.noun.determiner`
- Choose a different **export** format. [Test](examples/contrast.jsonl#L102)<br>
  right · `job format pipeline` · `export.noun.technical`

**Send out** (`verb`) · US /ɪkˈspɔɹt/ · GB /ɪkˈspɔːt/

- They **export** metrics daily. [Test](examples/contrast.jsonl#L80)<br>
  left · `$modal $subject please to` · `export.verb.action`

## import

**Incoming goods or data** (`noun`) · US /ˈɪmpɔɹt/ · GB /ˈɪmpɔːt/

- An **import** failed last night. [Test](examples/contrast.jsonl#L77)<br>
  left · `$determiner` · `import.noun.determiner`
- A nightly **import** job failed. [Test](examples/contrast.jsonl#L103)<br>
  right · `job statement pipeline` · `import.noun.technical`

**Bring in** (`verb`) · US /ɪmˈpɔɹt/ · GB /ɪmˈpɔːt/

- Please **import** the module. [Test](examples/contrast.jsonl#L78)<br>
  left · `$modal $subject please to` · `import.verb.action`

## kernel

**Central part** (`core`) · US /ˈkɝnəl/ · GB /ˈkɜːnəl/


## lead

**Heavy metal** (`metal`) · US /lɛd/ · GB /lɛd/

- A test detected **lead** paint. [Test](examples/contrast.jsonl#L22)<br>
  right · `paint poisoning pipes pipe oxide exposure dust acid -_acid` · `lead.metal.material`
- Keep away from molten **lead**. [Test](examples/contrast.jsonl#L105)<br>
  left · `molten metallic toxic` · `lead.metal.element`
- The sample was toxic. They examined the **lead**. [Test](examples/contrast.jsonl#L24)<br>
  adjacent · `smelted toxic smelter` · `lead.metal.context`
- They found **lead** contamination near the site. [Test](examples/contrast.jsonl#L146)<br>
  right · `sulfate sulphate solder smelting contamination` · `lead.metal.chemistry`

**Guide or be in front** (`guide`) · US /liːd/ · GB /liːd/

- She is our **lead** engineer. [Test](examples/contrast.jsonl#L23)<br>
  right · `singer actor developer engineer role guitarist vocalist author designer researcher` · `lead.guide.role`
- Which road will **lead** home? [Test](examples/contrast.jsonl#L104)<br>
  left · `will can could may might should would please` · `lead.guide.action`
- The detective reviewed the clues. They examined the **lead**. [Test](examples/contrast.jsonl#L25)<br>
  adjacent · `detective investigation clues` · `lead.guide.context`

## live

**Reside or stay alive** (`reside`) · US /lɪv/ · GB /lɪv/

- Where do you **live**? [Test](examples/contrast.jsonl#L15)<br>
  left · `i you we they people families residents birds children` · `live.reside.subject`
- We did not **live** nearby. [Test](examples/contrast.jsonl#L72)<br>
  left · `$modal $do $modal_$adverb $do_$adverb` · `live.reside.aux`
- They **live** here. [Test](examples/contrast.jsonl#L17)<br>
  right · `here there abroad nearby together alone` · `live.reside.location`
- I want to **live** with my parents. [Test](examples/contrast.jsonl#L106)<br>
  frame · `to_@_in to_@_on to_@_with` · `live.reside.infinitive`
- We now **live** in Maine. [Test](examples/contrast.jsonl#L133)<br>
  frame · `$subject_$frequency_@_$place $resident_$frequency_@_$place` · `live.reside.progression`
- Where do foxes **live** in winter? [Test](examples/contrast.jsonl#L134)<br>
  frame · `do_$resident_@ did_$resident_@ can_$resident_@` · `live.reside.question`
- Do they **live** longer in captivity? [Test](examples/contrast.jsonl#L135)<br>
  right · `forever longer happily peacefully` · `live.reside.duration`

**Active or in real time** (`active`) · US /laɪv/ · GB /laɪv/

- We watched a **live** concert. [Test](examples/contrast.jsonl#L18)<br>
  right · `$broadcast broadcasts streams shows events concerts feeds servers demos performances albums recordings music data updates coverage audience tv video chat` · `live.active.broadcast`
- The clinic is now **live**. [Test](examples/contrast.jsonl#L151)<br>
  left · `go goes went going gone is are was were now watch watched broadcast entirely` · `live.active.state`
- The go-**live** date shifted. [Test](examples/contrast.jsonl#L19)<br>
  left · `go_-` · `live.active.compound`
- They performed **live** in Madrid. [Test](examples/contrast.jsonl#L136)<br>
  left · `performed performing performs played playing singing sang televised streamed streaming` · `live.active.stage`
- Open the **live** preview. [Test](examples/contrast.jsonl#L137)<br>
  right · `dashboard preview reload migration traffic endpoint database environment deployment connection microphone transcript telemetry` · `live.active.technical`
- It was a **live**-action film. [Test](examples/contrast.jsonl#L138)<br>
  right · `-_stream -_streaming -_action -_blog` · `live.active.transmission`
- The site will go **live** in twenty minutes. [Test](examples/contrast.jsonl#L16)<br>
  frame · `go_@_in goes_@_in went_@_in going_@_in` · `live.active.timing`

## minute

**Sixty seconds** (`time`) · US /ˈmɪnət/ · GB /ˈmɪnət/

- Wait a **minute**. [Test](examples/contrast.jsonl#L44)<br>
  left · `a one each every per another last next` · `minute.time.duration`
- We took a five-**minute**-long break. [Test](examples/contrast.jsonl#L107)<br>
  right · `-_long` · `minute.time.compound`

**Very small** (`tiny`) · US /maɪˈnuːt/ · GB /maɪˈnjuːt/

- She found **minute** traces of salt. [Test](examples/contrast.jsonl#L45)<br>
  right · `details particles quantities amounts traces differences` · `minute.tiny.scale`

## object

**Thing** (`noun`) · US /ˈɑbdʒɛkt/ · GB /ˈɒbdʒekt/

- Describe this **object**. [Test](examples/contrast.jsonl#L52)<br>
  left · `an the this that each every my our your his her their` · `object.noun.determiner`

**Disagree** (`verb`) · US /əbˈdʒɛkt/ · GB /əbˈdʒɛkt/

- I **object** to the delay. [Test](examples/contrast.jsonl#L53)<br>
  left · `i we they you can could must will would should please` · `object.verb.disagree`

## permit

**Authorization document** (`noun`) · US /ˈpɝmɪt/ · GB /ˈpɜːmɪt/

- Show your **permit** please. [Test](examples/contrast.jsonl#L85)<br>
  left · `$determiner` · `permit.noun.determiner`

**Allow** (`verb`) · US /pɚˈmɪt/ · GB /pəˈmɪt/

- We **permit** only local traffic. [Test](examples/contrast.jsonl#L86)<br>
  left · `$modal $subject please to` · `permit.verb.action`

## present

**Gift or here now** (`noun`) · US /ˈpɹɛzənt/ · GB /ˈpɹɛzənt/

- Wrap the **present**. [Test](examples/contrast.jsonl#L56)<br>
  left · `a the this my our your his her their at` · `present.noun.determiner`

**Show or introduce** (`verb`) · US /pɹɪˈzɛnt/ · GB /pɹɪˈzɛnt/

- Please **present** your results. [Test](examples/contrast.jsonl#L57)<br>
  left · `i we they you can could must will would should please to` · `present.verb.show`

## project

**Planned undertaking** (`noun`) · US /ˈpɹɑdʒɛkt/ · GB /ˈpɹɒdʒekt/

- The **project** began in May. [Test](examples/contrast.jsonl#L50)<br>
  left · `a the this that each every my our your his her their` · `project.noun.determiner`

**Display or forecast** (`verb`) · US /pɹəˈdʒɛkt/ · GB /pɹəˈdʒɛkt/

- We **project** a profit. [Test](examples/contrast.jsonl#L51)<br>
  left · `i we they you can could must will would should please to` · `project.verb.display`

## queue

**Ordered waiting list** (`line`) · US /kjuː/ · GB /kjuː/


## read

**Base form or present tense** (`base`) · US /ɹiːd/ · GB /ɹiːd/

- Please **read** the contract. [Test](examples/contrast.jsonl#L1)<br>
  left · `$modal $do to please let's $modal_$adverb $do_$adverb` · `read.base.modal`
- The editor has **read** access. [Test](examples/contrast.jsonl#L5)<br>
  frame · `has_@_access have_@_access grant_@_access with_@_access need_@_access needs_@_access` · `read.base.permission`
- The mount is **read** only. [Test](examples/contrast.jsonl#L6)<br>
  frame · `is_@_only was_@_only are_@_only were_@_only` · `read.base.mode`
- It’s a **read**-only folder. [Test](examples/contrast.jsonl#L4)<br>
  frame · `@_-_only @_-_write @_-_me` · `read.base.hyphen`
- I often **read** aloud. [Test](examples/contrast.jsonl#L69)<br>
  clause · `daily regularly often usually every_day every_morning every_night` · `read.base.habit`
- It's my routine every morning. I **read** the paper. [Test](examples/contrast.jsonl#L9)<br>
  adjacent · `daily routinely habitually every_day every_morning every_night` · `read.base.routine`
- Did you **read** his message? [Test](examples/contrast.jsonl#L108)<br>
  left · `$modal_$subject $do_$subject` · `read.base.question`
- Did he **read** it? [Test](examples/contrast.jsonl#L124)<br>
  frame · `$modal_$singular_@ $do_$singular_@ $modal_$singular_$adverb_@ $do_$singular_$adverb_@` · `read.base.inversion`
- They could not even **read** the title. [Test](examples/contrast.jsonl#L126)<br>
  left · `must_not_ever should_not_ever did_not_even could_not_even` · `read.base.negation`
- Implement a **read**-modify-write cycle. [Test](examples/contrast.jsonl#L130)<br>
  frame · `@_-_modify_-_write @_/_write @_/_write_access` · `read.base.storage`
- These tools require **read** access. [Test](examples/contrast.jsonl#L131)<br>
  frame · `requires_@_access require_@_access allow_@_access allows_@_access grant_@_permission grants_@_access` · `read.base.access`
- Please carefully **read** each question. [Test](examples/contrast.jsonl#L132)<br>
  left · `please_also please_first please_carefully` · `read.base.request`

**Past tense or past participle** (`past`) · US /ɹɛd/ · GB /ɹɛd/

- They’ve **read** the notice. [Test](examples/contrast.jsonl#L3)<br>
  left · `$have $have_$adverb $have_$adverb_$adverb` · `read.past.perfect`
- Messages are often **read** late. [Test](examples/contrast.jsonl#L68)<br>
  left · `$be $be_$adverb $be_$adverb_$adverb` · `read.past.passive`
- I **read** the contract yesterday. [Test](examples/contrast.jsonl#L2)<br>
  clause · `yesterday earlier last_week last_night` · `read.past.time`
- Here is what happened yesterday. I **read** the paper. [Test](examples/contrast.jsonl#L10)<br>
  adjacent · `yesterday previously last_night last_week` · `read.past.retrospect`
- He **read** the entire manual. [Test](examples/contrast.jsonl#L110)<br>
  left · `he she it` · `read.past.singular`
- We **read** that story last year. [Test](examples/contrast.jsonl#L109)<br>
  clause · `ago last_month last_year` · `read.past.relative`
- Has she **read** my letter? [Test](examples/contrast.jsonl#L127)<br>
  frame · `$have_$singular_@ $have_$subject_@ $have_$singular_$adverb_@ $have_$subject_$adverb_@` · `read.past.question`
- I haven't yet **read** your notes. [Test](examples/contrast.jsonl#L128)<br>
  left · `hasn't hadn't haven't hasn't_yet hadn't_yet haven't_yet` · `read.past.contracted`
- The guest is well-**read**. [Test](examples/contrast.jsonl#L129)<br>
  left · `well_- much_- widely_- little_-` · `read.past.adjective`

## record

**Stored item or best result** (`noun`) · US /ˈɹɛkɚd/ · GB /ˈɹekɔːd/

- Play the **record**. [Test](examples/contrast.jsonl#L48)<br>
  left · `a the this that each every my our your his her their world` · `record.noun.determiner`
- Keep a separate audit **record**. [Test](examples/contrast.jsonl#L140)<br>
  left · `database audit patient medical criminal vinyl` · `record.noun.storage`

**Capture or log** (`verb`) · US /ɹɪˈkɔɹd/ · GB /ɹɪˈkɔːd/

- We **record** every game. [Test](examples/contrast.jsonl#L49)<br>
  left · `i we they you can could must will would should please to` · `record.verb.capture`
- **Record** a message after the tone. [Test](examples/contrast.jsonl#L141)<br>
  right · `their_audio a_video a_message your_voice a_call` · `record.verb.request`

## refuse

**Waste** (`waste`) · US /ˈɹɛfjuːs/ · GB /ˈɹɛfjuːs/

- The **refuse** truck arrived. [Test](examples/contrast.jsonl#L62)<br>
  right · `collection disposal truck bin` · `refuse.waste.collection`

**Decline** (`decline`) · US /ɹɪˈfjuːz/ · GB /ɹɪˈfjuːz/

- I **refuse** to leave. [Test](examples/contrast.jsonl#L63)<br>
  right · `to` · `refuse.decline.action`

## reject

**Discarded item** (`noun`) · US /ˈɹiːdʒɛkt/ · GB /ˈɹiːdʒɛkt/

- She picked a **reject**. [Test](examples/contrast.jsonl#L54)<br>
  left · `a the another` · `reject.noun.determiner`

**Decline** (`verb`) · US /ɹɪˈdʒɛkt/ · GB /ɹɪˈdʒɛkt/

- We **reject** damaged parts. [Test](examples/contrast.jsonl#L55)<br>
  left · `i we they you can could must will would should please to` · `reject.verb.decline`

## router

**Network device** (`network`) · US /ˈɹaʊtɚ/ · GB /ˈɹuːtə/

- Reset the wireless **router**. [Test](examples/contrast.jsonl#L92)<br>
  left · `wireless network internet broadband ethernet` · `router.network.equipment`
- The **router** dropped several packets. [Test](examples/contrast.jsonl#L112)<br>
  clause · `network wifi packets subnet modem` · `router.network.traffic`
- Check the modem first. The **router** needs attention. [Test](examples/contrast.jsonl#L111)<br>
  adjacent · `modem network packets` · `router.network.context`

**Cutting tool** (`tool`) · US /ˈɹaʊtɚ/ · GB /ˈɹaʊtə/

- Hold the plunge **router** firmly. [Test](examples/contrast.jsonl#L93)<br>
  left · `plunge woodworking handheld` · `router.tool.workshop`
- I used a **router** to cut the groove. [Test](examples/contrast.jsonl#L114)<br>
  clause · `timber groove plywood wood` · `router.tool.timber`
- The carpenter needed another tool. She bought a **router**. [Test](examples/contrast.jsonl#L113)<br>
  adjacent · `wood groove cabinetmaker carpenter` · `router.tool.context`

## schema

**Structure or plan** (`structure`) · US /ˈskiːmə/ · GB /ˈskiːmə/


## separate

**Distinct** (`apart`) · US /ˈsɛpɚət/ · GB /ˈsepəɹət/

- They took two **separate** rooms. [Test](examples/contrast.jsonl#L66)<br>
  left · `a two three several many` · `separate.apart.distinct`

**Divide** (`divide`) · US /ˈsɛpəɹeɪt/ · GB /ˈsɛpəɹeɪt/

- Please **separate** the tickets. [Test](examples/contrast.jsonl#L67)<br>
  left · `please should must will can could` · `separate.divide.action`
- Please **separate** the tickets. [Test](examples/contrast.jsonl#L67)<br>
  right · `the them these` · `separate.divide.target`

## tear

**Rip or split** (`rip`) · US /tɛɹ/ · GB /teə/

- Please **tear** the paper. [Test](examples/contrast.jsonl#L41)<br>
  left · `to will can could please` · `tear.rip.damage`
- The waves **tear** down the wall. [Test](examples/contrast.jsonl#L116)<br>
  right · `apart down open` · `tear.rip.apart`
- She showed me the **tear**. The fabric had split along the seam. [Test](examples/contrast.jsonl#L117)<br>
  adjacent · `cloth fabric ripped` · `tear.rip.context`

**Drop from the eye** (`eye`) · US /tɪɹ/ · GB /tɪə/

- A **tear** rolled down. [Test](examples/contrast.jsonl#L40)<br>
  right · `rolled trickled fell slid` · `tear.eye.motion`
- She was crying. She wiped away a **tear**. [Test](examples/contrast.jsonl#L115)<br>
  adjacent · `crying wept cheek` · `tear.eye.context`

## use

**Purpose or act of using** (`noun`) · US /juːs/ · GB /juːs/

- This **use** case matters. [Test](examples/contrast.jsonl#L58)<br>
  left · `a the this each every my our your his her their in for` · `use.noun.determiner`
- Careful **use** of water matters. [Test](examples/contrast.jsonl#L118)<br>
  right · `of` · `use.noun.purpose`
- Consider several valid **use** cases. [Test](examples/contrast.jsonl#L142)<br>
  frame · `a_@_case the_@_case common_@_cases valid_@_cases` · `use.noun.compound`

**Employ** (`verb`) · US /juːz/ · GB /juːz/

- They **use** cases for storage. [Test](examples/contrast.jsonl#L59)<br>
  left · `i we they you can could must will would should please to` · `use.verb.employ`
- **Use** this folder for drafts. [Test](examples/contrast.jsonl#L119)<br>
  right · `the these this your our my that` · `use.verb.direct`
- We don't **use** plastic here. [Test](examples/contrast.jsonl#L143)<br>
  left · `don't doesn't didn't never cannot can't won't` · `use.verb.negation`

## wind

**Moving air** (`air`) · US /wɪnd/ · GB /wɪnd/

- A cold **wind** rose. [Test](examples/contrast.jsonl#L26)<br>
  left · `the cold strong light heavy fierce gentle` · `wind.air.weather`
- The **wind** speed fell below ten knots. [Test](examples/contrast.jsonl#L120)<br>
  right · `blew blows speed turbine turbines farm power gust` · `wind.air.force`

**Turn or wrap** (`turn`) · US /waɪnd/ · GB /waɪnd/

- Please **wind** the clock. [Test](examples/contrast.jsonl#L27)<br>
  left · `to will can could please` · `wind.turn.action`
- The paths **wind** around a hill. [Test](examples/contrast.jsonl#L122)<br>
  right · `up down around` · `wind.turn.wrap`
- Could you **wind** my watch? [Test](examples/contrast.jsonl#L121)<br>
  left · `$modal_$subject` · `wind.turn.question`

## wound

**Injury or injure** (`injury`) · US /wuːnd/ · GB /wuːnd/

- Clean the deep **wound** carefully. [Test](examples/contrast.jsonl#L123)<br>
  left · `open deep gunshot stab` · `wound.injury.treatment`
- The **wound** healed. [Test](examples/contrast.jsonl#L42)<br>
  right · `healed healing care dressing` · `wound.injury.heal`

**Past tense of wind** (`wrapped`) · US /waʊnd/ · GB /waʊnd/

- The path **wound** around the lake. [Test](examples/contrast.jsonl#L43)<br>
  right · `around up down through` · `wound.wrapped.motion`
