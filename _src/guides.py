"""Content for the plain-HTML guide pages in /insights.

Edit here, then run:  python3 _src/build_guides.py
Each guide targets one low-competition, buyer-intent search phrase (see "keyword").
Body HTML uses the site's .prose-arch styles: <p>, <h2>, <h3>, <ul>, <ol>, <strong>, <a>.
"""

QUOTE = '<a href="/get-a-quote#quote">quote form</a>'

GUIDES = [
    {
        "slug": "adu-3d-rendering",
        "keyword": "ADU 3D rendering",
        "title": "ADU 3D Rendering & Floor Plans: See It Before You Build",
        "description": "3D renders and furnished floor plans for ADUs, garage conversions and backyard cottages — what they cost, what to send, and how they help before you build.",
        "eyebrow": "ADUs · Garage conversions",
        "date": "2026-11-26",
        "minutes": 7,
        "image": ("ranch-home-3d-floor-plan.webp", 1920, 1280,
                  "Furnished 3D floor plan of a single-story home with bedrooms, bathrooms, an open kitchen and living area and a covered deck",
                  "A furnished 3D floor plan shows every room, door and piece of furniture in one image — the clearest way to judge a small footprint like an ADU."),
        "related": [("3D Floor Plans", "/3d-floor-plans"), ("Exterior & Interior Rendering", "/3d-rendering-services"), ("Custom House Plans", "/custom-house-plans")],
        "body": f"""
<p>An accessory dwelling unit (ADU) — a backyard cottage, a garage conversion or an in-law suite — packs a whole home into a few hundred square feet. Every foot counts, and it is hard to judge a small space from a 2D drawing. <strong>ADU 3D rendering</strong> lets you, your family and your builder see the finished unit before construction starts: the layout, the furniture, the light and how it sits next to the main house.</p>
<h2>What an ADU 3D package usually includes</h2>
<ul>
<li><strong>A furnished 3D floor plan</strong> — the whole unit from above, walls cut at a readable height, with the bed, sofa, kitchen and bathroom in place. This answers the big question: does everything actually fit?</li>
<li><strong>Exterior renders</strong> — the ADU in your real backyard, with the main house, fence and landscaping, in daylight or at dusk.</li>
<li><strong>Interior renders</strong> — the main living space and kitchen at eye level, so you can choose finishes before you buy them.</li>
<li><strong>Optional walkthrough video</strong> — useful if you plan to rent the unit and want to market it before it is built.</li>
</ul>
<h2>Why it is worth doing for a small unit</h2>
<ul>
<li><strong>Catch layout mistakes early.</strong> A 30-inch walkway that looked fine on paper can feel tight with real furniture in it. It is far cheaper to move a wall on screen than on site.</li>
<li><strong>Get your household on the same page.</strong> Parents moving in, adult children or future tenants can see exactly what they are getting.</li>
<li><strong>Present to neighbors or an HOA.</strong> A realistic exterior view of the backyard often answers questions faster than elevations.</li>
<li><strong>Market a rental early.</strong> Renders and a 3D floor plan can go on a listing before construction is finished.</li>
</ul>
<h2>Garage conversions</h2>
<p>For a garage conversion, the existing walls, slab and roof set the limits. Send photos of the garage, its inside dimensions and the position of the garage door, windows and any plumbing. The 3D floor plan then shows how a bedroom, bathroom and kitchenette can fit inside the existing shell.</p>
<h2>What to send</h2>
<ul>
<li>The ADU floor plan — a PDF from your designer, a CAD file, or a hand sketch with measurements</li>
<li>A site plan or a rough sketch showing where the ADU sits relative to the main house</li>
<li>Photos of the backyard and the main house, so materials and roof style can match</li>
<li>Your finish ideas: flooring, cabinets, siding color — reference photos are perfect</li>
</ul>
<h2>Prices</h2>
<ul>
<li><strong>Furnished 3D floor plan:</strong> $99 per floor (up to 2,500 sq ft — most ADUs are well under this)</li>
<li><strong>Exterior render:</strong> $299 per view · <strong>Interior render:</strong> $249 per view</li>
<li><strong>Visualize package:</strong> $599 — 3D floor plan + 3 renders (2 exterior, 1 interior)</li>
<li><strong>Walkthrough video:</strong> from $990 for 60 seconds, modeling included</li>
</ul>
<p>See every option on the <a href="/pricing">pricing page</a>.</p>
<h2>A note on permits</h2>
<p>3D renders and floor plans are concept visuals for planning, presenting and marketing. ADU permit drawings — site plan, structural details, energy calculations — are prepared and stamped by a locally licensed designer, architect or engineer. Many clients order visuals first to agree on the design, then hand the approved layout to their permit designer.</p>
<p>Planning an ADU? Send your plan or sketch through the {QUOTE} and get a price within 24 hours.</p>
""",
        "faqs": [
            ("How much does a 3D rendering of an ADU cost?", "A furnished 3D floor plan starts at $99, exterior renders at $299 per view and interior renders at $249 per view. The Visualize package — a 3D floor plan plus 3 renders — is $599."),
            ("Can you render my ADU from a hand sketch?", "Yes. Add the main measurements to your sketch and send photos of the backyard. Without measurements, the result is an illustrative layout and is labeled that way."),
            ("Are ADU renders the same as permit drawings?", "No. Renders and 3D floor plans are concept visuals. Permit drawings are prepared and stamped by a locally licensed designer, architect or engineer."),
            ("How long does it take?", "A 3D floor plan takes 2–3 days and renders 3–5 days. Rush delivery in half the time is available for +30%."),
        ],
    },
    {
        "slug": "barndominium-3d-rendering",
        "keyword": "barndominium 3D rendering",
        "title": "Barndominium 3D Renderings & Floor Plans: Prices and Tips",
        "description": "Photoreal barndominium renders and furnished 3D floor plans from your plans or sketch — what to include, what it costs and what to decide before you build.",
        "eyebrow": "Barndominiums · Post-frame homes",
        "date": "2026-11-26",
        "minutes": 7,
        "image": ("magnolia-farmhouse-exterior.webp", 1920, 1280,
                  "Exterior render of a white board-and-batten single-story farmhouse with a dark metal-look roof, timber porch posts and a two-car garage",
                  "Board-and-batten siding, a dark roof and timber porch posts — the same choices most barndominium owners make. A render lets you compare them before you order materials."),
        "related": [("Custom House Plans", "/custom-house-plans"), ("Exterior & Interior Rendering", "/3d-rendering-services"), ("3D Walkthrough Videos", "/3d-walkthrough-video")],
        "body": f"""
<p>A barndominium is a simple shape — a big post-frame or steel building — but the decisions inside and out are anything but simple: the roof color, the wainscot, the porch, where the shop ends and the living space begins. <strong>Barndominium 3D rendering</strong> shows the finished home before you order the kit or pour the slab, so those decisions are made on screen instead of on site.</p>
<h2>What to render for a barndominium</h2>
<ul>
<li><strong>The front exterior</strong> — siding, roof and trim colors, wainscot, porch and windows. This is the image most owners share with family and their builder.</li>
<li><strong>An aerial view</strong> — the whole property: the barndo, shop doors, driveway and how it sits on the land.</li>
<li><strong>The great room</strong> — barndominiums are known for big open living spaces and high ceilings. An interior render shows the scale, the lighting and the finishes.</li>
<li><strong>A furnished 3D floor plan</strong> — how the bedrooms, baths, kitchen and shop connect, with real furniture in place.</li>
</ul>
<h2>Decisions a render helps you make</h2>
<ul>
<li><strong>Color combinations.</strong> White with a black roof, charcoal with wood accents, or a classic red barn look — compare two or three versions of the same view.</li>
<li><strong>Porch depth and posts.</strong> A wraparound porch changes the whole look of the building — and its cost.</li>
<li><strong>Window size and placement.</strong> Big metal walls can look blank; renders show where more glass makes the biggest difference.</li>
<li><strong>Shop size versus living space.</strong> A 3D floor plan makes the trade-off visible.</li>
</ul>
<h2>What to send</h2>
<ul>
<li>Your floor plan — from a kit supplier, a designer, or your own sketch with measurements</li>
<li>Building width, length and wall height, and the roof pitch if you know it</li>
<li>Photos of barndominiums you like, and your color choices</li>
<li>A photo or satellite view of the land, if you want the site shown</li>
</ul>
<h2>Prices</h2>
<ul>
<li><strong>Furnished 3D floor plan:</strong> $99 per floor (up to 2,500 sq ft)</li>
<li><strong>Exterior render:</strong> $299 per view · <strong>Aerial view:</strong> $399</li>
<li><strong>Visualize package:</strong> $599 — 3D floor plan + 2 exterior renders + 1 interior render</li>
<li><strong>Walkthrough package:</strong> $1,290 — 3D floor plan + 5 renders + a 60-second walkthrough video</li>
<li><strong>Color options:</strong> extra versions of the same view are quick to produce and quoted with your order</li>
</ul>
<p>Full details are on the <a href="/pricing">pricing page</a>.</p>
<h2>Plans, kits and permits</h2>
<p>Renders and 3D floor plans are concept visuals. If you are buying a kit, the supplier's engineered drawings still apply; if you are building from custom plans, a locally licensed designer or engineer prepares the permit set. Visuals help you agree on the design first. If you are still working out the layout itself, see <a href="/custom-house-plans">custom house plans</a>.</p>
<p>Ready to see your barndominium? Send your plan through the {QUOTE} and get a price within 24 hours.</p>
""",
        "faqs": [
            ("How much does a barndominium rendering cost?", "Exterior renders start at $299 per view and an aerial view is $399. The Visualize package — a furnished 3D floor plan plus 3 renders — is $599."),
            ("Can you show different color options?", "Yes. Extra color versions of the same view are quick to produce and are quoted with your order."),
            ("Do you make barndominium walkthrough videos?", "Yes. A 60-second walkthrough with modeling included starts at $990, or $1,290 as part of the Walkthrough package with a 3D floor plan and 5 renders."),
            ("Are the renders permit drawings?", "No. They are concept visuals. Permit drawings come from your kit supplier or a locally licensed designer or engineer."),
        ],
    },
    {
        "slug": "sketch-to-3d-floor-plan",
        "keyword": "turn sketch into 3D floor plan",
        "title": "How to Turn a Hand Sketch into a 3D Floor Plan",
        "description": "Turn a hand-drawn sketch or napkin drawing into a clean 2D and furnished 3D floor plan — how to measure, what to send, and what it costs.",
        "eyebrow": "Floor plans · How-to",
        "date": "2026-11-26",
        "minutes": 6,
        "image": ("family-home-3d-floor-plan.webp", 1536, 1024,
                  "Furnished 3D floor plan of a single-story family home with three bedrooms, two bathrooms, an open kitchen, dining and living area and a covered patio",
                  "The result: a furnished 3D floor plan that anyone can read at a glance."),
        "related": [("3D Floor Plans", "/3d-floor-plans"), ("Custom House Plans", "/custom-house-plans")],
        "body": f"""
<p>Most homes start as a sketch: a few rectangles on graph paper, a layout drawn on the back of an envelope, a photo of a plan marked up by hand. You do not need CAD software to <strong>turn a sketch into a 3D floor plan</strong>. A clear sketch with a few measurements is all a designer needs to produce a clean 2D plan and a furnished 3D floor plan you can share with family, a builder or a buyer.</p>
<h2>Step 1: Make the sketch readable</h2>
<ul>
<li>Draw each floor on its own sheet.</li>
<li>Label every room: "Kitchen", "Bedroom 2", "Laundry".</li>
<li>Mark doors with a gap in the wall and windows with a double line — it does not have to be pretty.</li>
<li>Show the stairs, if there are any, and which way they go up.</li>
</ul>
<h2>Step 2: Add the measurements that matter</h2>
<p>You do not need every dimension. These are enough for an accurate plan:</p>
<ul>
<li>The <strong>overall length and width</strong> of the house or each floor</li>
<li>The <strong>size of each room</strong>, for example 12' x 14'</li>
<li>The <strong>positions of doors and windows</strong> along each wall, roughly</li>
<li>The <strong>unit</strong> you used — feet and inches or meters</li>
</ul>
<p>If the house already exists, a tape measure and twenty minutes per floor will do it. Without measurements, the result can still be drawn, but it is presented as an illustrative layout, not a measured plan.</p>
<h2>Step 3: Take a clear photo</h2>
<p>Photograph the sketch from straight above in daylight, with the whole page in the frame. A phone photo is fine. If you have photos of the rooms, or pictures of homes you like, send them too — they guide the furniture and finishes.</p>
<h2>Step 4: Choose 2D, 3D or both</h2>
<ul>
<li><strong>2D floor plan</strong> — clean lines, room names and sizes. Best for documents, listings and contractors. <strong>$39 per floor.</strong></li>
<li><strong>Furnished 3D floor plan</strong> — walls cut at a readable height, floors finished, furniture in place. Best for understanding the space and showing it to others. <strong>$99 per floor.</strong></li>
</ul>
<p>The Plan package ($99) includes both a 2D and a furnished 3D floor plan of one floor up to 2,500 sq ft.</p>
<h2>Step 5: Review and refine</h2>
<p>You receive a preview to check: room sizes, door positions, furniture. Two rounds of changes are included, so if the kitchen island is too big or a door swings the wrong way, it is fixed before the final files. Most floor plans are delivered in 2–3 days.</p>
<h2>What about AI and apps?</h2>
<p>Floor plan apps and AI tools can trace a sketch quickly, and they are fine for a rough idea. They do not check your measurements, and they often guess at door positions and wall thickness. When the plan will be used to make real decisions — or shown to buyers — a plan drawn by a person who reads plans every day is worth the small extra cost.</p>
<p>Have a sketch? Upload a photo of it through the {QUOTE} and get a price within 24 hours. For more detail on drawing it yourself, read <a href="/insights/how-to-draw-house-plans">How to Draw House Plans</a>.</p>
""",
        "faqs": [
            ("Can you make a 3D floor plan from a hand sketch?", "Yes. A photo of the sketch with the main measurements is enough. Without measurements, the plan is drawn as an illustrative layout and labeled that way."),
            ("How much does it cost to turn a sketch into a floor plan?", "A 2D floor plan redraw is $39 per floor and a furnished 3D floor plan is $99 per floor. The Plan package includes both for $99."),
            ("How long does it take?", "Most floor plans are delivered in 2–3 days, with two rounds of changes included."),
            ("Do you need exact measurements?", "Overall dimensions and room sizes are enough for an accurate plan. Small details can be estimated and checked in the preview."),
        ],
    },
    {
        "slug": "home-addition-3d-rendering",
        "keyword": "home addition 3D rendering",
        "title": "Home Addition 3D Rendering: See Your Addition First",
        "description": "See a room addition, second story or extension on your real house before you build — what 3D renders show, what to send and what they cost.",
        "eyebrow": "Additions · Renovations",
        "date": "2026-11-26",
        "minutes": 6,
        "image": ("saguaro-desert-modern-exterior.webp", 1920, 1280,
                  "Exterior render of a single-story modern home with flat roofs, cream stucco and timber cladding around a pool courtyard",
                  "An exterior render shows how new roofs and walls meet the existing house — the part of an addition that is hardest to picture."),
        "related": [("Exterior & Interior Rendering", "/3d-rendering-services"), ("3D Floor Plans", "/3d-floor-plans"), ("For Home Builders", "/renderings-for-home-builders")],
        "body": f"""
<p>An addition is the hardest kind of project to picture. You know the house you live in, but not how a new bedroom wing, a second story or a sunroom will change the way it looks and works. <strong>Home addition 3D rendering</strong> shows the addition attached to your real house — the new roofline, the windows, the yard — before you commit to a builder's price.</p>
<h2>What a render shows that drawings do not</h2>
<ul>
<li><strong>How the roofs meet.</strong> Where the new roof ties into the old one decides whether an addition looks original or bolted on.</li>
<li><strong>Massing and scale.</strong> A second story can overwhelm a small house; a render shows it from the street, the way neighbors will see it.</li>
<li><strong>Backyard impact.</strong> How much yard you lose, and where the shade falls.</li>
<li><strong>Matching materials.</strong> Whether new siding and windows blend in or deliberately contrast.</li>
<li><strong>The new interior.</strong> How the new room connects to the existing kitchen or hallway, shown in a furnished 3D floor plan.</li>
</ul>
<h2>Who uses addition renders</h2>
<ul>
<li><strong>Homeowners</strong> deciding between two or three addition options before paying for full drawings.</li>
<li><strong>Contractors and builders</strong> who want to show clients the result and win the job — see <a href="/renderings-for-home-builders">renderings for home builders</a>.</li>
<li><strong>Anyone presenting to an HOA or neighbors</strong>, where a realistic view answers questions faster than elevations.</li>
</ul>
<h2>What to send</h2>
<ul>
<li>Photos of the house from the street and the back, plus the side where the addition goes</li>
<li>The addition plan or sketch with measurements, and the existing floor plan if you have one</li>
<li>Roof and siding materials you are considering</li>
<li>Any limits you already know — setbacks or a height limit from your local building department</li>
</ul>
<h2>Prices</h2>
<ul>
<li><strong>Exterior render:</strong> $299 per view — most additions need a street view and a backyard view</li>
<li><strong>Aerial view:</strong> $399 — shows the whole lot and how the addition sits on it</li>
<li><strong>Furnished 3D floor plan:</strong> $99 per floor, showing old and new rooms together</li>
<li><strong>Interior render:</strong> $249 per view</li>
</ul>
<p>Comparing options? Alternative versions of the same view are quoted with your order. See all prices on the <a href="/pricing">pricing page</a>.</p>
<h2>Renders first, permit drawings second</h2>
<p>A sensible order for most additions: check zoning and setbacks with your local building department, use renders to choose the design, then have a locally licensed designer or architect prepare the stamped permit drawings for the approved option. Renders are concept visuals, not construction documents.</p>
<p>Planning an addition? Send photos and your plan through the {QUOTE} and get a price within 24 hours.</p>
""",
        "faqs": [
            ("How much does a home addition rendering cost?", "Exterior renders are $299 per view and an aerial view is $399. Most additions need two exterior views; a furnished 3D floor plan of the new layout is $99 per floor."),
            ("Can you render the addition on photos of my real house?", "Yes. Send photos of the house from the street and the back; the addition is modeled with your existing house so the materials and roofline match."),
            ("Can I compare two addition designs?", "Yes. Alternative versions of the same view are quoted with your order, so you can compare options side by side."),
            ("Do renders replace permit drawings?", "No. They are concept visuals. A locally licensed designer or architect prepares the permit drawings for the design you choose."),
        ],
    },
    {
        "slug": "airbnb-3d-floor-plans",
        "keyword": "3D floor plan for Airbnb",
        "title": "3D Floor Plans for Airbnb & Vacation Rental Listings",
        "description": "Help guests understand your rental at a glance with a furnished 3D floor plan — what to include, where to put it in your listing, and what it costs.",
        "eyebrow": "Short-term rentals · Listings",
        "date": "2026-11-26",
        "minutes": 5,
        "image": ("two-bedroom-apartment-3d-floor-plan.webp", 1920, 1280,
                  "Furnished 3D floor plan of a two-bedroom apartment with an open living, dining and kitchen area, two bathrooms and a balcony",
                  "A furnished 3D floor plan of a two-bedroom rental: bed sizes, bathrooms and the balcony are clear in one image."),
        "related": [("3D Floor Plans", "/3d-floor-plans"), ("For Real Estate Agents", "/real-estate-3d-floor-plans")],
        "body": f"""
<p>Guests booking a vacation rental want to know a few things fast: how many beds, where they are, whether the bathrooms are shared, and whether there is somewhere to sit outside. Photos show what rooms look like, but not how they connect. A <strong>3D floor plan for your Airbnb</strong> or vacation rental answers those questions in one image.</p>
<h2>Why hosts add a floor plan</h2>
<ul>
<li><strong>Fewer questions before booking.</strong> "Is the second bedroom next to the bathroom?" is answered before it is asked.</li>
<li><strong>Clear sleeping arrangements.</strong> Groups and families can see which room has the king bed and which has bunks.</li>
<li><strong>A listing that stands out.</strong> Most listings in any area have photos; far fewer have a clear, furnished plan.</li>
<li><strong>Works for property managers too</strong>, who can use one consistent style across every unit they manage.</li>
</ul>
<h2>What to include</h2>
<ul>
<li>Every room labeled — "Bedroom 1 · King", "Bunk room", "Bathroom (shared)"</li>
<li>Real furniture in place, so bed sizes and seating are obvious</li>
<li>Outdoor spaces — deck, patio, hot tub, balcony</li>
<li>Your branding or property name, if you manage several rentals</li>
</ul>
<h2>App scans or a drawn plan?</h2>
<p>Some platforms let hosts scan a home with a phone to create a plan. That is quick, but scans can be rough around furniture and rarely look as clean as a drawn plan. A furnished 3D floor plan drawn from measurements is consistent, easy to read on a phone screen, and can be reused on your own website, in your direct-booking pages and in welcome guides.</p>
<h2>Where to put it in your listing</h2>
<p>Place the floor plan early in the photo order — second or third — rather than at the end, where many guests never scroll. Use the same image in your house manual so guests can find the laundry or the breaker box.</p>
<h2>What to send</h2>
<ul>
<li>An existing floor plan, or a sketch with room sizes (see <a href="/insights/sketch-to-3d-floor-plan">turning a sketch into a 3D floor plan</a>)</li>
<li>Your listing photos, so the furniture and colors match the real rooms</li>
<li>The bed sizes in each room and any labels you want shown</li>
</ul>
<h2>Prices</h2>
<ul>
<li><strong>Furnished 3D floor plan:</strong> $99 per floor (up to 2,500 sq ft)</li>
<li><strong>2D floor plan:</strong> $39 per floor</li>
<li><strong>Property managers:</strong> 10 branded 3D floor plans a month for $690 ($69 each) — see the <a href="/real-estate-3d-floor-plans">agent and manager plan</a></li>
</ul>
<p>Want a floor plan for your rental? Send your photos and plan through the {QUOTE} and get a price within 24 hours.</p>
""",
        "faqs": [
            ("How much does a 3D floor plan for an Airbnb cost?", "A furnished 3D floor plan is $99 per floor for homes up to 2,500 sq ft. Property managers can get 10 branded plans a month for $690."),
            ("Can the furniture match my real rental?", "Yes. Send your listing photos and the bed sizes in each room, and the furniture and colors are matched to the real home."),
            ("Do you need me to visit or scan the property?", "No. An existing plan or a sketch with room sizes, plus your listing photos, is enough."),
            ("Where should the floor plan go in my listing?", "Early in the photo order — second or third — so guests see it before they stop scrolling."),
        ],
    },
    {
        "slug": "kitchen-remodel-3d-rendering",
        "keyword": "kitchen remodel 3D rendering",
        "title": "Kitchen Remodel 3D Rendering: Catch Mistakes Before You Build",
        "description": "See your new kitchen before the cabinets are ordered — what a 3D kitchen rendering shows, the mistakes it catches, what to send and what it costs.",
        "eyebrow": "Kitchens · Remodels",
        "date": "2026-11-26",
        "minutes": 6,
        "image": ("walnut-stone-kitchen-interior.webp", 1536, 1024,
                  "Kitchen interior with walnut cabinetry, a stone waterfall island with three stools, brass pendant lights and a dining area beside large windows",
                  "Walnut cabinets, a stone waterfall island and brass pendants — a render shows how finishes work together before anything is ordered."),
        "related": [("Exterior & Interior Rendering", "/3d-rendering-services"), ("3D Floor Plans", "/3d-floor-plans"), ("For Architects & Designers", "/rendering-for-architects")],
        "body": f"""
<p>A kitchen remodel is one of the most expensive rooms you will ever build, and most of the money is committed the day the cabinets are ordered. <strong>Kitchen remodel 3D rendering</strong> shows the finished kitchen first — the layout, the cabinet color, the countertop, the lighting — so you can change your mind while it still costs nothing.</p>
<h2>Mistakes a render catches</h2>
<ul>
<li><strong>Island clearance.</strong> Too little space between the island and the counters makes a kitchen feel cramped; too much makes it tiring to cook in.</li>
<li><strong>Door and drawer conflicts.</strong> A dishwasher that blocks a drawer, or an oven door that hits the island.</li>
<li><strong>Finishes that clash.</strong> A cabinet color that looked right on a small sample can feel very different across a whole wall.</li>
<li><strong>Lighting.</strong> Where the pendants hang, and whether the work surfaces are lit.</li>
<li><strong>Proportions.</strong> Upper cabinets to the ceiling, or open shelves? A render shows both.</li>
</ul>
<h2>What you receive</h2>
<ul>
<li><strong>Interior renders</strong> of the kitchen from the angles that matter — usually the view from the dining or living area, and one along the main counter.</li>
<li><strong>A furnished 3D floor plan</strong>, if the remodel changes the layout or opens a wall.</li>
<li><strong>Finish options</strong> — the same view in two or three color schemes, so the choice is easy.</li>
</ul>
<h2>What to send</h2>
<ul>
<li>The kitchen plan with measurements, or a sketch with wall lengths and ceiling height</li>
<li>Photos of the current kitchen</li>
<li>Cabinet, countertop, backsplash and flooring choices — product links or photos</li>
<li>Appliance models or sizes, if you know them</li>
<li>Pictures of kitchens you like</li>
</ul>
<h2>Prices</h2>
<ul>
<li><strong>Interior render:</strong> $249 per view — most kitchens need one or two</li>
<li><strong>Furnished 3D floor plan:</strong> $99 per floor</li>
<li><strong>Finish options:</strong> extra versions of the same view are quoted with your order</li>
<li><strong>Kitchen designers and contractors:</strong> renders from your model at $199 each for 5+ a month — see <a href="/rendering-for-architects">rendering for architects and designers</a></li>
</ul>
<p>Two rounds of changes are included, and renders are usually delivered in 3–5 days. All prices are on the <a href="/pricing">pricing page</a>.</p>
<h2>Is it worth it?</h2>
<p>Against the cost of cabinets, countertops and installation, one or two renders are a small part of the budget — and they often prevent a far more expensive mistake. They also make conversations with your contractor easier: everyone is looking at the same picture.</p>
<p>Planning a kitchen remodel? Send your plan and finish choices through the {QUOTE} and get a price within 24 hours.</p>
""",
        "faqs": [
            ("How much does a 3D rendering of a kitchen remodel cost?", "An interior render is $249 per view; most kitchens need one or two. A furnished 3D floor plan of a new layout is $99 per floor."),
            ("Can I see different cabinet colors?", "Yes. Extra versions of the same view in different finishes are quoted with your order, so you can compare them side by side."),
            ("Can you match the exact products I plan to buy?", "Yes, closely. Send product links or photos for cabinets, countertops, backsplash and lighting."),
            ("How long does a kitchen rendering take?", "Usually 3–5 days, with two rounds of changes included. Rush delivery in half the time is +30%."),
        ],
    },
]
