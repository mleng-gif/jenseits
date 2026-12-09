# ---- per-case additions: reel, process, frame anatomy, credits -------------------
EXT = {
 'cbs': dict(
    reel=dict(items=[X['cbs-eye']], label='CBS EYE TRANSITION', cap='CBS Sports · network eye transition, as it played to air'),
    process=[('Brief', 'Overhaul the look and feel of the entire CBS Sports broadcast package, then launch the new design language at Super Bowl 50.'),
             ('Process', 'Designer and animator on the package; lead on the college football studio monitors; NFL team and player transitions; seasonal titles and greetings.'),
             ('Outcome', 'A Sports Emmy for Best Technical Team in 2016, and a body of work seen by 100M+ viewers.')],
    frame=dict(img=B('cbs-top25'), ratio='16/9', alt='Top 25 ranking monitor, annotated', safe=True, pins=[
        (33, 18, 'Ranking type', 'Condensed caps for the ranking, set tight to the top of the monitor.'),
        (58, 36, 'Team mark', 'The team logo locked to a white roundel, floating over a team-colour field.'),
        (14, 70, 'Studio set', 'The backplate is a 3D studio, with light falloff across glass and steel.')]),
    credits=[('Client', 'CBS Sports'), ('Michael Leng', 'Designer, Animator · Lead Designer, college football studio monitors'), ('Team', 'The CBS Sports graphics team'), ('Recognition', 'Sports Emmy Award 2016, Best Technical Team')]),
 'public': dict(
    reel=dict(items=[B('pub-sfD'), B('pub-sfB'), B('pub-sfC'), B('pub-sfA')], label='STYLEFRAMES A–D', cap='The Agentic Brokerage · styleframes A–D, cycling'),
    process=[('Brief', 'A keynote film introducing Public.com’s agentic brokerage, and a way for AI to move on screen.'),
             ('Process', 'Styleframes for the generated-asset sequences (prompt, index build, agent recap), then design and edit of the film.'),
             ('Outcome', 'The Agentic Brokerage keynote film, and a motion language for AI where clarity becomes conviction.')],
    frame=dict(img=B('pub-sfD'), ratio='16/9', alt='Styleframe D, annotated', safe=True, pins=[
        (50, 24, 'Prompt copy', 'A plain-language instruction, centred above the input.'),
        (52, 53, 'Input field', 'A white pill with a soft glow: the one bright object on a dark grid.'),
        (36, 72, 'Suggestion chips', 'Outlined chips with a sparkle glyph, running off the right edge to suggest more.')]),
    credits=[('Client', 'Public.com'), ('Michael Leng', 'Designer, Editor · Senior Brand & Motion Designer')]),
 'fubo': dict(
    reel=dict(items=[B('fubo-news')], label='FUBO NEWS OPEN', cap='Fubo News · show open'),
    process=[('Brief', 'A bold identity for a brand-new sports streaming channel, built to stand apart in a crowded sports media landscape.'),
             ('Process', 'Led ideation, creative direction and implementation of the brand library: lower thirds, score bugs, transitions, show opens and logo animations.'),
             ('Outcome', 'A full channel identity carried across the network’s original programming, scalable as the platform grows.')],
    frame=dict(img=B('fubo-slate'), ratio='16/9', alt='Fubo Sports Network slate, annotated', safe=True, pins=[
        (49, 50, 'Bracket lockup', 'The time slot sits inside the channel’s bracket device, shared with the logo animation.'),
        (86, 24, 'Ring system', 'Concentric rings carry the show colour out to the edges of the frame.'),
        (34, 72, 'Footage plate', 'Talent footage is duotoned and held inside the ring.')]),
    credits=[('Client', 'Fubo'), ('Michael Leng', 'Art Director, Animator, Designer')]),
 'cash': dict(
    reel=dict(items=[B('cash-invest')], label='CASH APP 16×9', cap='Investing · 16×9 cut'),
    process=[('Brief', 'A scalable performance-marketing system for Cash App across messaging, colour, palettes and app features.'),
             ('Process', 'One animation system, a variant matrix of headlines, palettes and products, stroke R&D, then testing and QA.'),
             ('Outcome', '98 assets in 16×9 and 9×16, from ideation to trafficking in under three weeks.')],
    frame=dict(img=B('cash-ph01'), ratio='9/16', alt='Cash Card ad frame, annotated', pins=[
        (32, 15, 'Headline', 'Heavy all-caps headline, swapped per message in the matrix.'),
        (62, 30, 'The stroke', 'The signature line that draws through every asset.'),
        (62, 62, 'Product', 'The Cash Card as hero, re-coloured per palette.')]),
    credits=[('Client', 'Cash App'), ('Michael Leng', 'Lead Animator, Systems Designer'), ('Producer', 'Thao Le'), ('Designer', 'Yaya Xu')]),
 'careerbuilder': dict(
    reel=dict(items=[B('cb-04'), B('cb-02'), B('cb-06')], label='KINETIC TYPE · 4×5', cap='Three of the six 4×5 social assets', ratio='4/5', cols=3),
    process=[('Brief', 'A social campaign that leans into the pain points of job hunting, built to stop the scroll.'),
             ('Process', 'One career theme per asset, bold kinetic type in CareerBuilder’s colours and fonts, designed mobile-first.'),
             ('Outcome', 'Six 4×5 assets for Instagram, Facebook and LinkedIn, and more engagement across CareerBuilder’s social channels.')],
    frame=dict(img=B('cb-05'), ratio='4/5', alt='Job search frame, annotated', pins=[
        (50, 33, 'Kinetic headline', 'Condensed caps stacked into a block, centred in the feed-safe area.'),
        (52, 64, 'Search field', 'A keysmash typed into the search bar: the frustration, played as a gag.')]),
    credits=[('Client', 'CareerBuilder'), ('Michael Leng', 'Creative direction, Design, Animation')]),
 'max': dict(
    reel='WALL',
    process=[('Brief', 'Motion portraits of Mississippi’s cultural icons for a 10′×40′ media wall that visitors walk alongside.'),
             ('Process', 'Led animation, production, rendering and delivery, composed and rendered in 4K for a 40-foot wall.'),
             ('Outcome', 'A permanent installation at the Mississippi Arts + Entertainment Experience, featured in DesignRush’s Best Videos.')],
    frame=dict(img=B('max-r1'), ratio='8/3', alt='4K working comp, annotated', pins=[
        (48, 48, 'Particle portrait', 'The face resolves out of points, so it reads up close and from across the room.'),
        (12, 30, 'Dark field', 'A near-black ground keeps the wall from washing out the gallery.')]),
    credits=[('Client', 'Gallagher Design · Mississippi Arts + Entertainment Experience'), ('Michael Leng', 'Lead Animator, Designer, Compositor'), ('Press', 'DesignRush, Best Videos')]),
 'intuit': dict(
    reel=dict(items=[B('intuit-taxi-loop')], label='TAXI TOPPER · OOH', cap='“Will I have tech mentors?” · animated taxi topper', ratio='7/2'),
    process=[('Brief', 'Make Intuit a premier option for top tech talent, and affirm it as a leading, innovative tech company where careers advance.'),
             ('Process', 'Four engineers filmed at home on green screen, directed remotely, then composited into a sci-fi world.'),
             ('Outcome', '16 assets and 4 hero films in about five weeks, running on Volta screens and taxi tops.')],
    frame=dict(img=B('intuit-justin'), ratio='16/9', alt='Final composite, annotated', safe=True, pins=[
        (45, 26, 'Talent plate', 'An engineer shot at home on green screen, keyed and composited.'),
        (14, 42, 'Code layer', 'Projected code wraps the room and ties the film to the work.'),
        (70, 26, 'Holographic arc', 'A UI ring frames the talent and carries the sci-fi language.')]),
    credits=[('Client', 'Intuit'), ('Michael Leng', 'Lead Designer, Animator, Compositor'), ('Production', 'Directed remotely')]),
 'pbs': dict(
    reel=dict(items=[B('st-title')], label='SPACE TIME TITLE', cap='Space Time title card · from a 2015 animation export', ratio='3/2', fit='contain'),
    process=[('Brief', 'A visual identity for a new PBS Digital Studios series about astrophysics, hosted by Gabe Perez-Giz.'),
             ('Process', 'Original design and episode animation at Kornhaber Brown: the title, the diagram language and weekly episode graphics.'),
             ('Outcome', 'A weekly series, released every Wednesday, with 700,000+ subscribers at the time.')],
    frame=dict(img=B('st-title'), ratio='3/2', alt='Space Time title card, annotated', pins=[
        (50, 34, 'Wordmark', 'Heavy rounded caps, extruded and stacked SPACE over TIME.'),
        (12, 48, 'Satellite', 'Flat spot illustrations orbit the title.'),
        (81, 70, 'Astronaut', 'A second spot character; the illustrations keep the tone light.')]),
    credits=[('Client', 'PBS Digital Studios'), ('Studio', 'Kornhaber Brown'), ('Host', 'Gabe Perez-Giz'), ('Michael Leng', 'Original Designer, Animator')]),
 'verneek': dict(
    reel=dict(items=[B('vk-helpful')], label='VERNEEK · TAGLINE', cap='“Your helpful AI by Verneek” · wordmark animation'),
    process=[('Brief', 'What does a conversational AI brain look like, and what is the voice of AI?'),
             ('Process', 'Orb studies and iterations on the voice of AI, then a logo build: particles that find each other and become the mark.'),
             ('Outcome', 'A mark, a wordmark animation, an orb system and in-context composites for the brand.')],
    frame=dict(img=B('vk-logo'), ratio='16/9', alt='Verneek lockup, annotated', pins=[
        (52, 36, 'Mark', 'A faceted line drawing, with nodes at the vertices like a network.'),
        (51, 82, 'Wordmark', 'A rounded sans set wide under the mark.'),
        (80, 30, 'Gradient ground', 'Violet to black, so the iridescent mark can glow.')]),
    credits=[('Client', 'Verneek'), ('Michael Leng', 'Senior Brand Designer · brand development, asset ideation, direction')]),
 'yuanfen': dict(
    reel=dict(items=[B('lab-yf-souls')], label='YUANFEN · LIVE CAPTURE', cap='yuánfèn · captured from the live piece in a browser'),
    process=[('Idea', '缘分 is the sense that some meetings were always going to happen. The piece gives that feeling a body.'),
             ('Build', 'Two 25,000-particle souls on a toroidal flow field, a permanent exchange when they merge, and an FM-synthesis score.'),
             ('Live', 'v14.2, one view-source-able file, running in the browser on Vercel.')],
    frame=None,
    credits=[('Michael Leng', 'Concept, design, code, sound'), ('Stack', 'WebGL · Three.js · Tone.js'), ('Version', 'v14.2')]),
 'voidmatter': dict(
    reel=dict(items=[B('lab-vd-field')], label='UNTITLED · LIVE CAPTURE', cap='Untitled (I–VIII) · captured from the live piece in a browser'),
    process=[('Idea', 'A universe that watches how you move and learns from it, until a black hole arrives.'),
             ('Build', 'Accretion disc and particle systems, screen-space lensing, relativistic Doppler beaming, a blackbody ramp.'),
             ('Live', 'Graded to match yuánfèn, and running in the browser on Vercel.')],
    frame=None,
    credits=[('Michael Leng', 'Concept, design, code'), ('Stack', 'Three.js · GLSL · Tone.js')]), 'amity': dict(
    reel=dict(items=[B('amity-cover')], label='COVER · PAINTED KEY ART', cap='Cover · Val and Biru on the volcanic shore as the Leviathan and the Dragon meet over the sea', ratio='1800/1018'),
    process=[('Idea', 'A sealed island, five divine beasts and a Stonekeeper who can see ahead, learning to stop reading ahead: a book about presence over prediction.'),
             ('System', 'A visual thesis first, then palettes and material languages per civilization, a power-colour language, a scale lineup and three fixed treatments for every chapter.'),
             ('Now', 'The manuscript is at v14, about 119,000 words, with the world board open alongside it.')],
    frame=None,
    credits=[('Michael Leng', 'Author · world design · art direction'), ('Series', 'The Amity Trilogy, Book Two')]),
}

# ---- Yahoo Finance + Public.com (two-part) additions ----
import re as _re
_reel_band = reel_band


def reel_band(*a, **k):
    h = _reel_band(*a, **k)
    def sw(m):
        src = m.group(1)
        if src not in VIDS:
            return m.group(0)
        return f'<video src="{src}" autoplay muted loop playsinline preload="metadata" aria-label="{m.group(2)}" style="{m.group(3)}"></video>'
    return _re.sub(r'<img src="([^"]+)" alt="([^"]*)" loading="lazy" style="([^"]*)">', sw, h)


EXT['yf'] = dict(
    reel=dict(items=[B('yf-v-moderna'), B('yf-v-concessions'), B('yf-v-segments')], label='MONOCOLOR · LIVE BUILDS', cap='Monocolor charts building in reading order · 150 frames, five seconds each', ratio='3/2', cols=3),
    process=[('Brief', 'Lead the modernization of Yahoo Finance’s visual systems: one scalable visual infrastructure for live broadcast, financial data visualization, editorial storytelling and social content.'),
             ('Process', 'Audit what airs and publishes, set one grammar per surface (price first on air, one colour in print), then build templates, motion specs and live-building chart engines.'),
             ('Outcome', 'An overhauled on-air data-viz system, Market Frames (8 core screens, 11 new templates and slates, 12 on-air layouts each mapped to one graphics shell), a rebuilt editorial chart system (21 diagram kinds from one engine) and a redesigned social system.')],
    frame=dict(img=B('mf-price-card'), ratio='1920/1080', alt='Refreshed on-air price card, annotated', safe=True, pins=[
        (22, 37, 'Price leads', 'The last price is the largest thing on screen, set in one heavy weight.'),
        (13, 15, 'Logo plate', 'The company mark shrinks to a small plate beside the name and ticker.'),
        (86, 43, 'Previous close', 'A dashed line gives every intraday move something to be measured against.'),
        (14, 64, 'Change pill', 'Percent change sits in a tinted pill, with the point change beside it.')]),
    credits=[('Client', 'Yahoo Finance'), ('Michael Leng', 'Senior Designer · design lead: Market Frames, slates, Monocolor charts, social')])

EXT['public'].update(
    reel=dict(items=[B('pub-v-rebates'), B('pub-v-options'), B('pub-v-rebate')], label='ACTIVE TRADING · 9×16', cap='Public.com growth ads · active trading, rebates and options', ratio='9/16', cols=3),
    process=[('Brief', 'Part 1: a strong identity with no repeatable motion system. Part 2: launch Public’s AI products with a clear, credible story.'),
             ('Process', 'Ad templates first (dynamic image, UI forward, chart forward), then variable creative and TikTok; then an editorial system, the swarms sequence, keynotes, bento explainers and plugins.'),
             ('Outcome', 'Several multi-million-impression ads, a more legible brand, and The Agentic Brokerage keynote film.')])
