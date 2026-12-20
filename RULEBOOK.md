# English pronunciation rules

[Edit the rules](openpron/rules.tsv) or [add a contrast example](CONTRIBUTING.md).
Run `python3 -m tools.rulebook > RULEBOOK.md` to refresh this view.

Each rule selects a meaning. The dialect selects its sounds.
Read a space as a choice between patterns. An underscore connects consecutive tokens.
The symbol `@` marks the word under consideration. A dollar sign refers to a token group.

A frame takes priority over a neighboring token. A neighboring token takes priority over a clause cue.
A cue from the previous or following sentence has the lowest priority.
The resolver leaves tied readings open. A single dictionary reading needs no context.

## Token groups

- `$be` includes am is are was were be been being.
- `$have` includes have has had i've we've they've you've.
- `$modal` includes can could may might must should shall will would cannot can't couldn't won't wouldn't shouldn't mustn't.
- `$do` includes did do does don't didn't doesn't.
- `$adverb` includes not still often never already always just widely frequently usually regularly commonly rarely generally recently seldom sometimes also.
- `$broadcast` includes broadcast stream show event concert feed server demo performance album recording.
- `$determiner` includes the a an this that every each our your his her their my.
- `$subject` includes i you we they.

## attribute

**Property** (`noun`) · US /ˈætɹəbjuːt/ · GB /ˈætɹɪbjuːt/

- left · `$determiner` · `attribute.noun.determiner`
- left · `html xml data` · `attribute.noun.technical`

**Assign a cause** (`verb`) · US /əˈtɹɪbjuːt/ · GB /əˈtɹɪbjuːt/

- left · `$modal $subject please to` · `attribute.verb.action`

## bass

**Fish** (`fish`) · US /bæs/ · GB /bæs/

- left · `striped largemouth smallmouth sea` · `bass.fish.species`
- adjacent · `fishing angler anglers lake pond caught aquarium` · `bass.fish.water`

**Low pitch** (`music`) · US /beɪs/ · GB /beɪs/

- right · `guitar player line drum clef solo` · `bass.music.instrument`
- left · `plays played playing double electric` · `bass.music.play`
- adjacent · `orchestra band rehearsal concert musician` · `bass.music.sound`

## bow

**Bend forward or front of a ship** (`bend`) · US /baʊ/ · GB /baʊ/

- left · `take_a took_a please must` · `bow.bend.gesture`
- right · `down before` · `bow.bend.direction`
- adjacent · `applause curtain ship sailor` · `bow.bend.context`
- right · `of_the_ship of_the_ferry of_the_boat` · `bow.bend.ship`

**Curved weapon or knot** (`arch`) · US /boʊ/ · GB /bəʊ/

- right · `tie arrow string` · `bow.arch.knot`
- left · `longbow hunting wooden` · `bow.arch.weapon`
- adjacent · `archer archery quiver ribbon arrows` · `bow.arch.context`

## cache

**Temporary storage** (`storage`) · US /kæʃ/ · GB /kæʃ/


## close

**Near** (`near`) · US /kloʊs/ · GB /kləʊs/

- right · `to by friend friends relative relatives call` · `close.near.distance`

**Shut or end** (`shut`) · US /kloʊz/ · GB /kləʊz/

- left · `please must will should can could` · `close.shut.action`
- right · `the this your all` · `close.shut.target`

## console

**Control panel** (`noun`) · US /ˈkɑnsoʊl/ · GB /ˈkɒnsəʊl/

- left · `$determiner` · `console.noun.determiner`
- left · `debug game serial browser developer` · `console.noun.technical`

**Comfort** (`verb`) · US /kənˈsoʊl/ · GB /kənˈsəʊl/

- left · `$modal $subject please to` · `console.verb.action`

## content

**Information or substance** (`material`) · US /ˈkɑntɛnt/ · GB /ˈkɒntent/

- right · `creators creator management type types` · `content.material.subject`
- left · `the this its digital written` · `content.material.article`

**Satisfied** (`satisfied`) · US /kənˈtɛnt/ · GB /kənˈtɛnt/

- right · `with` · `content.satisfied.state`

## contract

**Agreement** (`noun`) · US /ˈkɑntɹækt/ · GB /ˈkɒntɹækt/

- left · `$determiner` · `contract.noun.determiner`

**Shrink or enter an agreement** (`verb`) · US /kənˈtɹækt/ · GB /kənˈtɹækt/

- left · `$modal $subject please to` · `contract.verb.action`

## daemon

**Background service** (`service`) · US /ˈdiːmən/ · GB /ˈdiːmən/


## dove

**Bird** (`bird`) · US /dʌv/ · GB /dʌv/

- left · `white mourning turtle` · `dove.bird.kind`
- right · `flew cooed` · `dove.bird.flight`

**Past tense of dive** (`dived`) · US /doʊv/ · GB /dəʊv/

- right · `into under underwater` · `dove.dived.motion`

## export

**Outgoing goods or data** (`noun`) · US /ˈɛkspɔɹt/ · GB /ˈekspɔːt/

- left · `$determiner` · `export.noun.determiner`
- right · `job format pipeline` · `export.noun.technical`

**Send out** (`verb`) · US /ɪkˈspɔɹt/ · GB /ɪkˈspɔːt/

- left · `$modal $subject please to` · `export.verb.action`

## import

**Incoming goods or data** (`noun`) · US /ˈɪmpɔɹt/ · GB /ˈɪmpɔːt/

- left · `$determiner` · `import.noun.determiner`
- right · `job statement pipeline` · `import.noun.technical`

**Bring in** (`verb`) · US /ɪmˈpɔɹt/ · GB /ɪmˈpɔːt/

- left · `$modal $subject please to` · `import.verb.action`

## kernel

**Central part** (`core`) · US /ˈkɝnəl/ · GB /ˈkɜːnəl/


## lead

**Heavy metal** (`metal`) · US /lɛd/ · GB /lɛd/

- right · `paint poisoning pipes pipe oxide exposure dust acid -_acid` · `lead.metal.material`
- left · `molten metallic toxic` · `lead.metal.element`
- adjacent · `smelted toxic smelter` · `lead.metal.context`

**Guide or be in front** (`guide`) · US /liːd/ · GB /liːd/

- right · `singer actor developer engineer role guitarist vocalist author designer researcher` · `lead.guide.role`
- left · `will can could may might should would please` · `lead.guide.action`
- adjacent · `detective investigation clues` · `lead.guide.context`

## live

**Reside or stay alive** (`reside`) · US /lɪv/ · GB /lɪv/

- left · `i you we they people families residents birds children` · `live.reside.subject`
- left · `$modal $do $modal_$adverb $do_$adverb` · `live.reside.aux`
- right · `here there abroad nearby together alone` · `live.reside.location`
- frame · `to_@_in to_@_on to_@_with` · `live.reside.infinitive`

**Active or in real time** (`active`) · US /laɪv/ · GB /laɪv/

- right · `$broadcast broadcasts streams shows events concerts feeds servers demos performances albums recordings music data updates coverage audience tv video chat` · `live.active.broadcast`
- left · `go goes went going gone is are was were now watch watched broadcast entirely` · `live.active.state`
- left · `go_-` · `live.active.compound`

## minute

**Sixty seconds** (`time`) · US /ˈmɪnət/ · GB /ˈmɪnət/

- left · `a one each every per another last next` · `minute.time.duration`
- right · `-_long` · `minute.time.compound`

**Very small** (`tiny`) · US /maɪˈnuːt/ · GB /maɪˈnjuːt/

- right · `details particles quantities amounts traces differences` · `minute.tiny.scale`

## object

**Thing** (`noun`) · US /ˈɑbdʒɛkt/ · GB /ˈɒbdʒekt/

- left · `an the this that each every my our your his her their` · `object.noun.determiner`

**Disagree** (`verb`) · US /əbˈdʒɛkt/ · GB /əbˈdʒɛkt/

- left · `i we they you can could must will would should please` · `object.verb.disagree`

## permit

**Authorization document** (`noun`) · US /ˈpɝmɪt/ · GB /ˈpɜːmɪt/

- left · `$determiner` · `permit.noun.determiner`

**Allow** (`verb`) · US /pɚˈmɪt/ · GB /pəˈmɪt/

- left · `$modal $subject please to` · `permit.verb.action`

## present

**Gift or here now** (`noun`) · US /ˈpɹɛzənt/ · GB /ˈpɹɛzənt/

- left · `a the this my our your his her their at` · `present.noun.determiner`

**Show or introduce** (`verb`) · US /pɹɪˈzɛnt/ · GB /pɹɪˈzɛnt/

- left · `i we they you can could must will would should please to` · `present.verb.show`

## project

**Planned undertaking** (`noun`) · US /ˈpɹɑdʒɛkt/ · GB /ˈpɹɒdʒekt/

- left · `a the this that each every my our your his her their` · `project.noun.determiner`

**Display or forecast** (`verb`) · US /pɹəˈdʒɛkt/ · GB /pɹəˈdʒɛkt/

- left · `i we they you can could must will would should please to` · `project.verb.display`

## queue

**Ordered waiting list** (`line`) · US /kjuː/ · GB /kjuː/


## read

**Base form or present tense** (`base`) · US /ɹiːd/ · GB /ɹiːd/

- left · `$modal $do to please let's $modal_$adverb $do_$adverb` · `read.base.modal`
- frame · `has_@_access have_@_access grant_@_access with_@_access need_@_access needs_@_access` · `read.base.permission`
- frame · `is_@_only was_@_only are_@_only were_@_only` · `read.base.mode`
- frame · `@_-_only @_-_write @_-_me` · `read.base.hyphen`
- clause · `daily regularly often usually every_day every_morning every_night` · `read.base.habit`
- adjacent · `daily routinely habitually every_day every_morning every_night` · `read.base.routine`
- left · `$modal_$subject $do_$subject` · `read.base.question`

**Past tense or past participle** (`past`) · US /ɹɛd/ · GB /ɹɛd/

- left · `$have $have_$adverb $have_$adverb_$adverb` · `read.past.perfect`
- left · `$be $be_$adverb $be_$adverb_$adverb` · `read.past.passive`
- clause · `yesterday earlier last_week last_night` · `read.past.time`
- adjacent · `yesterday previously last_night last_week` · `read.past.retrospect`
- left · `he she it` · `read.past.singular`
- clause · `ago last_month last_year` · `read.past.relative`

## record

**Stored item or best result** (`noun`) · US /ˈɹɛkɚd/ · GB /ˈɹekɔːd/

- left · `a the this that each every my our your his her their world` · `record.noun.determiner`

**Capture or log** (`verb`) · US /ɹɪˈkɔɹd/ · GB /ɹɪˈkɔːd/

- left · `i we they you can could must will would should please to` · `record.verb.capture`

## refuse

**Waste** (`waste`) · US /ˈɹɛfjuːs/ · GB /ˈɹɛfjuːs/

- right · `collection disposal truck bin` · `refuse.waste.collection`

**Decline** (`decline`) · US /ɹɪˈfjuːz/ · GB /ɹɪˈfjuːz/

- right · `to` · `refuse.decline.action`

## reject

**Discarded item** (`noun`) · US /ˈɹiːdʒɛkt/ · GB /ˈɹiːdʒɛkt/

- left · `a the another` · `reject.noun.determiner`

**Decline** (`verb`) · US /ɹɪˈdʒɛkt/ · GB /ɹɪˈdʒɛkt/

- left · `i we they you can could must will would should please to` · `reject.verb.decline`

## router

**Network device** (`network`) · US /ˈɹaʊtɚ/ · GB /ˈɹuːtə/

- left · `wireless network internet broadband ethernet` · `router.network.equipment`
- clause · `network wifi packets subnet modem` · `router.network.traffic`
- adjacent · `modem network packets` · `router.network.context`

**Cutting tool** (`tool`) · US /ˈɹaʊtɚ/ · GB /ˈɹaʊtə/

- left · `plunge woodworking handheld` · `router.tool.workshop`
- clause · `timber groove plywood wood` · `router.tool.timber`
- adjacent · `wood groove cabinetmaker carpenter` · `router.tool.context`

## schema

**Structure or plan** (`structure`) · US /ˈskiːmə/ · GB /ˈskiːmə/


## separate

**Distinct** (`apart`) · US /ˈsɛpɚət/ · GB /ˈsepəɹət/

- left · `a two three several many` · `separate.apart.distinct`

**Divide** (`divide`) · US /ˈsɛpəɹeɪt/ · GB /ˈsɛpəɹeɪt/

- left · `please should must will can could` · `separate.divide.action`
- right · `the them these` · `separate.divide.target`

## tear

**Rip or split** (`rip`) · US /tɛɹ/ · GB /teə/

- left · `to will can could please` · `tear.rip.damage`
- right · `apart down open` · `tear.rip.apart`
- adjacent · `cloth fabric ripped` · `tear.rip.context`

**Drop from the eye** (`eye`) · US /tɪɹ/ · GB /tɪə/

- right · `rolled trickled fell slid` · `tear.eye.motion`
- adjacent · `crying wept cheek` · `tear.eye.context`

## use

**Purpose or act of using** (`noun`) · US /juːs/ · GB /juːs/

- left · `a the this each every my our your his her their in for` · `use.noun.determiner`
- right · `of` · `use.noun.purpose`

**Employ** (`verb`) · US /juːz/ · GB /juːz/

- left · `i we they you can could must will would should please to` · `use.verb.employ`
- right · `the these this your our my that` · `use.verb.direct`

## wind

**Moving air** (`air`) · US /wɪnd/ · GB /wɪnd/

- left · `the cold strong light heavy fierce gentle` · `wind.air.weather`
- right · `blew blows speed turbine turbines farm power gust` · `wind.air.force`

**Turn or wrap** (`turn`) · US /waɪnd/ · GB /waɪnd/

- left · `to will can could please` · `wind.turn.action`
- right · `up down around` · `wind.turn.wrap`
- left · `$modal_$subject` · `wind.turn.question`

## wound

**Injury or injure** (`injury`) · US /wuːnd/ · GB /wuːnd/

- left · `open deep gunshot stab` · `wound.injury.treatment`
- right · `healed healing care dressing` · `wound.injury.heal`

**Past tense of wind** (`wrapped`) · US /waʊnd/ · GB /waʊnd/

- right · `around up down through` · `wound.wrapped.motion`
