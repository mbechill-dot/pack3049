# -*- coding: utf-8 -*-
"""Page content for the Pack 3049 site.

Each entry is: filename -> (browser title, meta description, body HTML).
Edit the HTML here and re-run build.py, or edit the generated .html files
directly if you prefer. Both work.
"""

FACEBOOK = "https://www.facebook.com/groups/784285322261671"
BAND = "https://band.us/n/a8a0b4Jfwc2b5"        # the pack-wide BAND group
BAND_CAMP = "https://www.band.us/n/a3a3bacae6h2c"  # summer camp chat, camp page only

ORDER = [
    "index.html", "join.html", "calendar.html", "popcorn.html",
    "camp.html", "gallery.html", "faq.html", "contact.html",
    "register.html", "404.html", "kayaks.html",
]

CONTACTS = """<div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>"""

PAGES = {}

# Simple white glyphs that sit inside the rank patches.
PAW = ('<svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true">'
       '<circle cx="13" cy="17" r="5"/><circle cx="23" cy="12" r="5.4"/>'
       '<circle cx="33" cy="16" r="4.8"/><circle cx="40" cy="26" r="4"/>'
       '<path d="M23 22c-6.5 0-12 5.4-12 11 0 4 3 6.4 6.4 6.4 2.2 0 3.4-1.1 5.6-1.1s3.4 1.1 5.6 1.1c3.4 0 6.4-2.4 6.4-6.4 0-5.6-5.5-11-12-11z"/>'
       '</svg>')
TENT = ('<svg viewBox="0 0 48 48" aria-hidden="true">'
        '<path d="M24 8 4 39h40z" fill="#fff"/>'
        '<path d="M24 21 15.5 39h17z" fill="#0b1c14" opacity=".38"/>'
        '</svg>')
ARROW = ('<svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true">'
         '<path d="M6 21h22v-8l14 11-14 11v-8H6z"/>'
         '<circle cx="12" cy="9" r="2.6"/><circle cx="21" cy="6" r="2.1"/>'
         '<circle cx="12" cy="39" r="2.6"/><circle cx="21" cy="42" r="2.1"/>'
         '</svg>')


def icons(s):
    return (s.replace("{paw}", PAW)
             .replace("{tent}", TENT)
             .replace("{arrow}", ARROW))


# ---------------------------------------------------------------- HOME
PAGES["index.html"] = (
    'Cub Scout Pack 3049 | Leo, Indiana',
    'Cub Scout Pack 3049 in Leo, Indiana. Kindergarten through 5th grade boys and girls. Den meetings Mondays at 6:30 PM at Cedar Creek Church.',
    r'''
<!-- TONIGHT: Crossover and Awards. Shows on December 14 only, above everything else. -->
<section class="section section--pine tonight" id="tonight" data-from="2026-12-14" data-until="2026-12-14">
  <div class="wrap">
    <div class="bigevent tonight__card">
      <span class="tonight__tag">Tonight &middot; December 14</span>
      <h2 class="tonight__title">Arrow of Light Crossover and Awards Ceremony</h2>
      <p class="lede" style="max-width:70ch">One of the biggest nights of the Scouting year. Our Arrow of Light Scouts cross over to
         Scouts BSA, and we celebrate what every Scout in the pack has earned this fall. Bring the whole family and come cheer
         them on.</p>
      <div class="bigevent__meta">
        <div><span class="k">When</span><span class="v">Tonight, 6:30 PM<small>Our December pack meeting</small></span></div>
        <div><span class="k">Where</span><span class="v">Cedar Creek Church<small>12606 Leo Road, Fort Wayne</small></span></div>
        <div><span class="k">Wear</span><span class="v">Class A uniform<small>Dress your best for the photos</small></span></div>
        <div><span class="k">Who</span><span class="v">The whole family<small>Grandparents and family are welcome</small></span></div>
      </div>
      <div class="grid grid--2" style="align-items:start;gap:1.2rem 2.4rem">
        <div>
          <h3 style="margin:0 0 .6rem">What to expect tonight</h3>
          <ol class="steps">
            <li><strong>Summer camp awards.</strong> Extra adventure loops and pins earned at camp, plus a first look at this summer's camp.</li>
            <li><strong>Den awards.</strong> Lions, Tigers, Wolves, Bears and Webelos. Each den leader shares what the den did this fall, then
                calls every Scout forward to receive their awards.</li>
            <li><strong>The Arrow of Light Crossover.</strong> Our 10 Arrow of Light Scouts take their first step on the trail to Eagle.
                Leaders share the twelve points of the Scout Law, each Scout crosses the bridge from Pack 3049 into a Scouts BSA troop,
                and Troop 2 welcomes its new members with a new neckerchief.</li>
            <li><strong>The Scout Oath, together.</strong> Our new Scouts say it for the first time as members of Scouts BSA.</li>
            <li><strong>Celebration with cake!</strong></li>
          </ol>
        </div>
        <div>
          <h3 style="margin:0 0 .6rem">Good to know</h3>
          <ul class="checklist checklist--yes">
            <li><strong>Arrow of Light parents:</strong> you will be invited to the front to meet your Scout at the end of the bridge, where
                they will present you with your final Cub Scout Parent Pin. Have someone ready with a camera.</li>
            <li><strong>Winter weather:</strong> rain may turn to snow tonight. Please allow extra travel time and drive safely.</li>
            <li><strong>See the kayaks:</strong> our two kayaks for Camp Chief Little Turtle, Serenity and Firefly, will be on display.</li>
            <li><strong>Den duties:</strong> Lions handle setup and cleanup, and Arrow of Light runs the flag ceremony.</li>
          </ul>
        </div>
      </div>
      <div class="btn-row" style="margin-top:1.4rem">
        <a class="btn btn--primary" href="https://maps.google.com/?q=12606+Leo+Rd,+Fort+Wayne,+IN+46845">Directions to Cedar Creek Church</a>
        <a class="btn btn--solid" href="kayaks.html">See the kayak gift</a>
      </div>
    </div>
  </div>
</section>

<section class="hero">
  <div class="wrap">
    <span class="eyebrow">Leo, Indiana &middot; Pokagon District</span>
    <h1 class="hero__title">
      <span class="hero__pack">Cub Scout Pack 3049</span>
      <span class="hero__tag">Muddy boots. Big ideas. <em>Every Monday.</em></span>
    </h1>
    <p class="lede">Campfires, water rockets, pinewood cars that go way too fast, and 78 kids figuring out what they are capable of. Pack 3049 has been doing this in Leo for more than 90 years. Kindergarten through 5th grade, boys and girls, everybody welcome.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="register.html">Join the pack</a>
      <a class="btn btn--ghost" href="calendar.html">See what's coming up</a>
    </div>
  </div>
  <svg class="hero__patch" viewBox="0 0 200 200" aria-hidden="true" focusable="false">
    <defs>
      <path id="patch-ring" d="M100,100 m-70,0 a70,70 0 1,1 140,0 a70,70 0 1,1 -140,0"></path>
    </defs>
    <circle cx="100" cy="100" r="96" fill="#ffc93c"></circle>
    <circle cx="100" cy="100" r="90" fill="#123021"></circle>
    <circle cx="100" cy="100" r="86" fill="none" stroke="#ffc93c" stroke-width="2" stroke-dasharray="6 6"></circle>
    <circle cx="100" cy="100" r="63" fill="#1a4530"></circle>
    <circle cx="100" cy="100" r="63" fill="none" stroke="#ff6b35" stroke-width="3"></circle>
    <text fill="#ffc93c" font-family="Space Mono, monospace" font-weight="700" font-size="13" letter-spacing="2">
      <textPath href="#patch-ring" startOffset="0" textLength="440" lengthAdjust="spacingAndGlyphs">CUB SCOUT PACK 3049 &#183; LEO, INDIANA &#183;</textPath>
    </text>
    <path d="M100 56l10.5 17h-6l8.5 14.5h-6L116 104H84l9-16.5h-6L95.5 73h-6z" fill="#ffc93c"></path>
    <rect x="97.5" y="102" width="5" height="9" rx="1.5" fill="#ff6b35"></rect>
    <text x="100" y="131" text-anchor="middle" fill="#7fc49a" font-family="Space Mono, monospace" font-weight="700" font-size="9.5" letter-spacing="1.8">DO YOUR BEST</text>
  </svg>
</section>

<section class="section" id="finish" data-until="2026-11-23">
  <div class="wrap">
    <div class="bigevent" style="border-color:var(--fire-500)">
      <div class="pu__head" style="display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:.4rem 1.2rem">
        <div>
          <span class="eyebrow">Last day of the popcorn sale</span>
          <h2 style="margin:0">Tonight is the end of the popcorn sale. Let's finish strong!</h2>
        </div>
        <span class="muted" style="font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase">Figures as of Monday afternoon, November 23</span>
      </div>
      <p class="lede" style="max-width:72ch;margin-top:1rem">This is it. Every sale, every donation and every online order rung in
         <strong>by tonight, Monday, November 23</strong> counts toward your Scout's total, adds to their Amazon gift card, and
         helps pay for the pack's year. After tonight nothing more can be added. One more ask, one more text, one more sale: it all counts.</p>

      <div class="facts" style="margin-top:1.6rem">
        <div class="fact"><div class="fact__num">$58,784</div><div class="fact__label">sold so far, product, donations and online orders</div></div>
        <div class="fact"><div class="fact__num">2,439</div><div class="fact__label">containers of popcorn sold</div></div>
        <div class="fact"><div class="fact__num">50</div><div class="fact__label">Scouts with their year covered at $525</div></div>
        <div class="fact"><div class="fact__num">17</div><div class="fact__label">free summer camps earned at $1,600</div></div>
        <div class="fact"><div class="fact__num">5</div><div class="fact__label">families in the Winner's Circle at $3,000</div></div>
      </div>


      <div class="grid grid--2" style="align-items:start;margin-top:2rem">
        <div>
          <h3 style="margin-top:0">How to make today count</h3>
          <ul class="checklist checklist--yes">
            <li><strong>One last ask.</strong> A few texts to grandparents, neighbors and coworkers, a quick walk around the block after school, or a stop at a neighbor's door. Most of what sells today will come from asks that take two minutes.</li>
            <li><strong>Sell what you already have at home.</strong> Every container you sell today is one you do not have to bring back tonight.</li>
            <li><strong>Donations count dollar for dollar.</strong> Ring them in Square as a donation under your Scout's name.</li>
            <li><strong>Online orders count too</strong>, and they ship straight to the customer. Share your Scout's link one more time today.</li>
            <li><strong>Ring every sale in Square under your Scout's name before the end of the night.</strong> A sale that is not in Square does not count toward a milestone, or toward the gift card.</li>
            <li><strong>Carrying a buyout?</strong> A sale to a customer is your best move. Every $1 sold takes about 57 cents off the buyout, and at $525 per Scout it is gone.</li>
          </ul>
        </div>
        <div>
          <h3 style="margin-top:0">Milestones within reach</h3>
          <div class="bigevent__meta" style="margin-top:.4rem">
            <div><span class="k">$525 per Scout</span><span class="v">The year is covered<small>The buyout drops to $0. At our average of about $21 a container, $100 short is about 5 containers.</small></span></div>
            <div><span class="k">$1,600</span><span class="v">Free summer camp<small>Seventeen free camps earned so far. A few families are only a sale or two away.</small></span></div>
            <div><span class="k">$3,000</span><span class="v">The Winner's Circle<small>Five families are in. Congratulations, and thank you.</small></span></div>
            <div><span class="k">Every dollar</span><span class="v">4% back as an Amazon gift card<small>No minimum. $400 sold earns $16, $1,000 earns $40, $3,000 earns $120. It is your Scout's to keep.</small></span></div>
          </div>
          <div class="btn-row" style="margin-top:1.2rem">
            <a class="btn btn--primary" href="popcorn.html#calculator">Check your Scout's number</a>
            <a class="btn btn--solid" href="popcorn.html#update">Full sale update</a>
          </div>
        </div>
      </div>

      <div class="alert" style="margin-top:2rem">
        <h3 style="margin-top:0">Tonight, Monday, November 23, is the last popcorn day</h3>
        <p>Pack meeting at 6:30 PM at Cedar Creek Church (Monarch Butterfly Conservation, plus the first word on the
           Pinewood Derby). <strong>All unsold popcorn comes back tonight</strong>, and every sale needs to be in Square by
           the end of the night. Nothing can be added after tonight.</p>
      </div>

      <h3 style="margin-top:2.25rem">After tonight: how settling up works</h3>
      <div class="grid grid--2" style="align-items:start">
        <div>
          <ul class="checklist">
            <li><strong>Do not write a check yet.</strong> Final sales figures and each family's number go out the week of November 23, after the audit. Wait for that packet.</li>
            <li><strong>One check per family, payable to "Pack 3049," due Tuesday, December 1.</strong> It covers three things: the cash sales you collected and are holding, any buyout if a Scout finished short of $525, and the $100 registration if it is not paid yet.</li>
            <li><strong>Please hold popcorn and buyout checks until after Thanksgiving.</strong> We finish the final audit first.</li>
            <li><strong>Please do not turn in cash.</strong> One check lets the pack follow every dollar from your sale to the pack's account.</li>
            <li>Registration can be paid any time in Square. If you do, it comes off your check.</li>
            <li>Card sales and online orders went straight to the pack, so they are never part of what you owe.</li>
          </ul>
        </div>
        <div>
          <div class="card">
            <h3>Example: one Scout, $400 sold</h3>
            <p class="muted" style="margin-top:-.4rem">$250 paid by card, $150 in cash. Registration not paid yet.</p>
            <table class="rota rota--example">
              <tbody>
                <tr><td>1. Cash sales you are holding</td><td style="text-align:right">$150.00</td></tr>
                <tr><td>2. Buyout: $300 x ($125 short / $525)</td><td style="text-align:right">$71.43</td></tr>
                <tr><td>3. Registration</td><td style="text-align:right">$100.00</td></tr>
                <tr><td><strong>Check to Pack 3049</strong></td><td style="text-align:right"><strong>$321.43</strong></td></tr>
              </tbody>
            </table>
            <p class="muted" style="margin-bottom:0">This Scout also earns a $16 Amazon gift card. The <a href="popcorn.html#calculator">calculator</a> runs the same math for your family; the final packet has the official numbers.</p>
          </div>
        </div>
      </div>
      <p class="muted" style="margin-top:1.4rem">Think your number is off, or need popcorn to finish a sale today? Start with your den leader, then the Popcorn
         Kernel, or post in the <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a>.</p>
    </div>
  </div>
</section>

<section class="section" id="settle" data-from="2026-11-24" data-until="2026-12-07">
  <div class="wrap">
    <div class="bigevent">
      <span class="eyebrow">Popcorn settle up &middot; new deadline</span>
      <h2>Settle up by Monday, December 7</h2>
      <p class="lede" style="max-width:72ch">The council gave the pack an extension on our popcorn payment, which was due Friday,
         December 4. <strong>Our new deadline to settle up is Monday, December 7.</strong> Getting checks in as early as possible
         still helps, since the pack pays the council the full invoice.</p>
      <div class="grid grid--2" style="align-items:start;margin-top:1.4rem">
        <div>
          <h3 style="margin-top:0">One check per family covers three things</h3>
          <ol class="essentials">
            <li><strong>All the cash you collected</strong> from popcorn sales and donations.</li>
            <li><strong>Your buyout</strong>, if your Scout sold less than $525. It is prorated: $300 x (525 minus sales) / 525 per Scout.</li>
            <li><strong>Registration</strong>, if it has not been paid in Square yet: $100 per Scout, less one $10 sibling discount per family and the leader discount.</li>
          </ol>
          <p>Card sales already went to the pack, so do not include those.</p>
          <ul class="checklist">
            <li><strong>Make checks out to "Pack 3049"</strong> with your Scout's name on the memo line.</li>
            <li><strong>Bring it to the meeting on Monday, December 7</strong> (6:30 PM, Cedar Creek Church), or ask the Popcorn Kernel about dropping it off sooner.</li>
            <li><strong>Checks are best:</strong> card fees cost the pack about 3%. If a check is not possible, you can pay by card in Square using <strong>Popcorn Settle Up</strong>.</li>
            <li>Please do not turn in cash.</li>
          </ul>
          <div class="btn-row" style="margin-top:1rem">
            <a class="btn btn--primary" href="popcorn.html#calculator">Estimate your number</a>
            <a class="btn btn--solid" href="popcorn.html#update">How we finished</a>
          </div>
        </div>
        <div>
          <div class="card">
            <h3>Example: one Scout, $400 sold</h3>
            <p class="muted" style="margin-top:-.4rem">$250 paid by card, $150 in cash. Registration not paid yet.</p>
            <table class="rota rota--example">
              <tbody>
                <tr><td>1. Cash sales you are holding</td><td style="text-align:right">$150.00</td></tr>
                <tr><td>2. Buyout: $300 x ($125 short / $525)</td><td style="text-align:right">$71.43</td></tr>
                <tr><td>3. Registration</td><td style="text-align:right">$100.00</td></tr>
                <tr><td><strong>Check to Pack 3049</strong></td><td style="text-align:right"><strong>$321.43</strong></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card" style="margin-top:1.2rem">
            <h3>Not sure of your amount?</h3>
            <p>Ask the Popcorn Kernel, Michael Bechill, through your den leader or the <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a>.
               He will send your family's number, along with a full audit of your Scout's Square sales and signed checkout
               sheets if you would like one.</p>
            <p class="muted" style="margin-bottom:0"><strong>A note on registration:</strong> earlier this fall some registrations were rung in
               Square with the pack's old discounts, which Square applied to every Scout instead of once per family. If yours was
               paid that way, you paid what the register charged and nothing more is owed.</p>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-bottom:0">
        <p><strong>How we finished:</strong> $61,327, our second best year ever. 37 families covered their Scout's year, 18 Scouts
           earned free camp, and 5 families made the Winner's Circle. Thank you for all the hours on doorsteps, at booths and at
           the table. The Scouts did an amazing job.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="kayak-gift">
  <div class="wrap">
    <div class="grid grid--2" style="align-items:center">
      <div>
        <span class="eyebrow">A gift to Camp Chief Little Turtle</span>
        <h2>Two kayaks for the CCLT waterfront</h2>
        <p>Pack 3049 is giving two tandem kayaks, <strong>Serenity</strong> and <strong>Firefly</strong>, to Camp Chief
           Little Turtle so future Scouts can enjoy the water for years to come.<span data-until="2026-12-14"> See them at the Crossover and Awards
           Ceremony on <strong>Monday, December 14 at 6:30 PM</strong> at Cedar Creek Church.</span><span data-from="2026-12-15"> They were on display
           at our Crossover and Awards Ceremony on December 14 and are headed to camp.</span></p>
        <div class="calc__bar kayak-bar" role="img" aria-label="__KAYAK_RAISED__ raised of __KAYAK_TOTAL__"><i style="width:__KAYAK_PCT__%"></i></div>
        <div class="calc__scale"><span>__KAYAK_RAISED__ raised</span><span>__KAYAK_REMAINING__ to go</span></div>
        <div class="btn-row" style="margin-top:1.3rem">
          <a class="btn btn--primary" href="kayaks.html">See the kayak gift</a>
          <a class="btn btn--solid" href="kayaks.html#give">Help us finish it</a>
        </div>
      </div>
      <div>
        __KAYAK_ART__
      </div>
    </div>
  </div>
</section>

<section class="section" id="meetings" data-until="2026-12-14">
  <div class="wrap">
    <div class="bigevent">
      <div class="flyer">
        <figure class="flyer__pin">
          <a href="images/upcoming-meetings-2026-11.jpg">
            <img src="images/upcoming-meetings-2026-11.jpg" width="1102" height="1427" loading="lazy" alt="Cub Scout Pack 3049 Upcoming Meetings flyer. Learn, serve, explore, grow. November 9: Cubservation, conservation and community service, with a 10 minute flag ceremony, 25 minutes for Lions, Tigers and Wolves with Metea, 25 minutes for Bears and Webelos with Metea, and 25 minutes of den specific choice; service with Metea, learn about Metea's community service opportunities and how our dens can get involved. November 16: Flag Respect and Etiquette, first 20 minutes flag ceremony and flag folding, afterward den specific choice. November 23: Monarch Butterfly Conservation, Champions for Nature, 10 minute flag ceremony and announcements introducing the Pinewood Derby; dens can use the day as a work day, a planning day, or to begin or continue a project; remaining time den specific. November 30: No Cub Scouts, extended Thanksgiving break; pack meeting is not held so leaders can spend time with family; this day can be added for your den to catch up on adventures. December 7: Camping Essentials, station rotation of hands on camping skills such as gear, setup and safety, then 15 to 20 minutes of den specific work. December 14: Arrow of Light Crossover and Awards, celebrate our Arrow of Light Scouts as they cross over to Scouts BSA and recognize Scout achievements and awards.">
          </a>
          <figcaption class="flyer__cap">Tap the flyer to open it full size</figcaption>
        </figure>
        <div>
          <span class="eyebrow">Through the winter break</span>
          <h2>The next six Mondays</h2>
          <p class="lede">Every meeting is at Cedar Creek Church at 6:30 PM unless BAND says otherwise.
             Here is what each night is about, so you know what your Scout is walking into.</p>

          <div class="table-scroll">
            <table class="rota rota--stack">
              <caption class="visually-hidden">Upcoming Monday meetings, November 9 to December 14</caption>
              <thead><tr><th scope="col">Date</th><th scope="col">Theme</th><th scope="col">What happens</th></tr></thead>
              <tbody>
                <tr data-date="2026-11-09"><td><strong>Nov 9</strong></td><td><strong>Cubservation</strong><br><span class="muted">Conservation and community service</span></td><td>Flag ceremony, then Metea County Park leads two sessions: Lions, Tigers and Wolves first, Bears and Webelos second. Learn about Metea's service opportunities and how our dens can get involved. Dens finish with their own choice.</td></tr>
                <tr data-date="2026-11-16"><td><strong>Nov 16</strong></td><td><strong>Flag Respect and Etiquette</strong></td><td>First 20 minutes: flag ceremony and flag folding. Then den specific choice. <strong>Watch BAND for the location.</strong></td></tr>
                <tr data-date="2026-11-23"><td><strong>Nov 23</strong></td><td><strong>Monarch Butterfly Conservation</strong><br><span class="muted">Champions for Nature, pack meeting</span></td><td>Flag ceremony and announcements, including the first word on the <strong>Pinewood Derby</strong>. Dens choose a work day, a planning day, or start a habitat project. Also the <strong>last day of the popcorn sale</strong>.</td></tr>
                <tr data-date="2026-11-30"><td><strong>Nov 30</strong></td><td><strong>No Cub Scouts</strong><br><span class="muted">Extended Thanksgiving break</span></td><td>No pack meeting, so leaders can be with family. A den may use the night to catch up on adventures; your den leader will say if yours is meeting.</td></tr>
                <tr data-date="2026-12-07"><td><strong>Dec 7</strong></td><td><strong>Camping Essentials</strong></td><td>Three hands on stations, 10 minutes each: <strong>knot tying</strong>, a <strong>tent setup race</strong>, and <strong>s'mores with fire safety</strong> (an adult leader lights and tends the fire). Then 15 to 20 minutes of den work on the Camping Adventure.<span data-until="2026-12-07"> <a href="#camping-plan">See the station plan</a>.</span></td></tr>
                <tr data-date="2026-12-14"><td><strong>Dec 14</strong></td><td><strong>Arrow of Light Crossover and Awards</strong><br><span class="muted">Pack meeting</span></td><td>Celebrate our Arrow of Light Scouts as they cross over to Scouts BSA, and recognize the fall's achievements and awards. Dress your best in Class A uniforms; grandparents and family are welcome. Our two kayaks for Camp Chief Little Turtle will be on display. <a href="kayaks.html">About the gift</a>.</td></tr>
              </tbody>
            </table>
          </div>

          <div class="btn-row" style="margin-top:1.4rem">
            <a class="btn btn--primary" href="calendar.html">Full schedule</a>
            <a class="btn btn--solid" href="https://maps.google.com/?q=12606+Leo+Rd,+Fort+Wayne,+IN+46845">Directions to the church</a>
          </div>
        </div>
      </div>

      <div id="camping-plan" data-until="2026-12-07" style="margin-top:2.5rem">
        <h3>How the December 7 night runs</h3>
        <p>Camping Essentials is a 30 minute rotation through three stations, about 10 minutes each, with Scouts
           split into three groups. Younger Scouts pair with an older buddy at the knot station. Only adults handle
           the fire, and it is not out until it is cool to the touch. Dress for a cold night: hats, gloves, warm layers.</p>
        <div class="grid grid--3" style="align-items:start">
          <div class="card card--stem"><h3>1. Knot tying</h3><p>A square knot and a bowline with thick rope, demonstrated slowly, then tried. Ages 5 to 7 do the square knot with an older buddy. Finish with a challenge: tie the square knot on your own.</p></div>
          <div class="card card--stem"><h3>2. Tent setup race</h3><p>A small tent laid out flat. The group raises it together, stakes the corners, and gets timed from flat to standing. Collapse, reset, and the next group tries to beat the time. Cheer teamwork, not just speed.</p></div>
          <div class="card card--stem"><h3>3. S'mores and fire safety</h3><p>Fire lit and tended by an adult leader; Scouts stay outside the ring. Walk, never run, keep back, and practise stop, drop and roll. S'mores from pre packed kits, adults roast for the youngest. Wrappers in the trash bag.</p></div>
        </div>
        <figure class="widebill" style="max-width:620px;margin-left:auto;margin-right:auto">
          <a href="images/camping-rotations-2026-12-07.jpg">
            <img src="images/camping-rotations-2026-12-07.jpg" width="1179" height="1466" loading="lazy" alt="Camping Rotations plan for the Cub Scout pack meeting, ages 5 to 11, December, 30 minutes across 3 stations. Timeline: 0 to 2 minutes welcome, explain the 3 stations and split into 3 groups; 2 to 12 rotation 1, each group at its first station; 12 to 22 rotation 2, rotate on the whistle or timer; 22 to 30 rotation 3, ending with a 2 minute wrap up. Station 1, Knot Tying, 10 minutes: demo a square knot and a bowline with thick rope, hand out rope and let Scouts try both, younger Scouts ages 5 to 7 do just the square knot paired with an older buddy, finish with a challenge to tie the square knot correctly on your own; leader tip, thick rope is much easier for little hands than paracord or string. Station 2, Tent Setup Race: start with a small pop up or 2 person tent laid out flat, the group clips or threads the poles, raises the tent and stakes the corners, time the group from start to standing tent, collapse, reset and let the next group try to beat the time; leader tip, keep it fun not competitive, cheer fast teamwork. Station 3, Campfire S'mores and Fire Safety: fire ready on arrival and an adult leader lights and tends it, Scouts stay outside the fire ring; fire safety first, walk never run, keep back, practise stop drop and roll; make s'mores from pre packed kits, adults roast for the youngest, older Scouts use long sticks one at a time; eat together and all wrappers go in the trash bag; leader tip, cold night, hats, gloves, warm layers, water bucket by the fire to put it out at the end. Supply list: thick rope, 3 lengths per group; 1 small tent per group or 1 tent shared with a timer; tent poles and stakes, complete set; graham crackers, chocolate, marshmallows, 1 kit per Scout; long roasting sticks, 1 per Scout, plus plates, napkins, trash bag; timer or whistle; station signs optional; firewood and lighter, adults only, plus bucket of water. Wrap up, last 2 minutes: ask what was hardest, ask what you would do differently on a real campout, remind everyone only adults manage the fire and it is not out until it is cool to the touch.">
          </a>
          <figcaption>The station plan leaders are working from. Tap to open it full size.</figcaption>
        </figure>
      </div>
    </div>
  </div>
</section>

<section class="section section--pine" id="volunteer" data-until="2026-12-31">
  <div class="wrap">
    <div class="flyer">
      <figure class="flyer__pin">
        <a href="images/volunteer-roles-2026.jpg">
          <img src="images/volunteer-roles-2026.jpg" width="1102" height="1427" loading="lazy" alt="Cub Scout Pack 3049 Needs You flyer. Help keep Pack 3049 strong, active and full of adventure. We are looking for dedicated volunteers to fill key leadership and support roles. Open volunteer positions: Popcorn Kernel and Assistant Popcorn Kernel, lead and support our annual popcorn fundraiser, coordinate with council, manage orders and inventory, and help Scouts reach their goals. Committee Chair, lead the pack committee, run meetings, and ensure the pack has the support, planning and resources it needs. Co-Cubmaster, share leadership of the pack program with the Cubmaster, be the first to events, plan the schedule, and lead pack meetings and other activities. Pack Trainer, ensure leaders and committee members complete all required training, track training status, and help new volunteers get started. Assistant Treasurer, provide continuity and financial oversight by supporting the Treasurer with records, payments, reimbursements and financial reporting. Advancement Coordinator, enter advancements into Scoutbook, order awards from council, and organize award distribution. Pinewood Derby Coordinator, plan and run the pack's Pinewood Derby, manage car registration and rules, organize the race and equipment such as track and timing, recruit volunteers, and coordinate awards. Other activity specific volunteers, help lead and organize special events and activities throughout the year such as camping, hiking, service projects, Blue and Gold, community events and more. Interested? Contact Nicole Howard, Co-Cubmaster, howardfamily411@gmail.com.">
        </a>
        <figcaption class="flyer__cap">Tap the flyer to open it full size</figcaption>
      </figure>
      <div>
        <span class="eyebrow">Pack 3049 needs you</span>
        <h2>Open volunteer roles, and why they matter</h2>
        <p class="lede">Everything this pack does, from popcorn to the Pinewood Derby, is run by parents who
           said yes. Several key roles are open right now. None of them require Scouting experience, all of
           them come with help getting started, and most are shared jobs.</p>

        <div class="grid grid--2" style="align-items:start;gap:1rem 1.4rem;margin-top:1.4rem">
          <div class="card card--stem">
            <h3>Popcorn Kernel and Assistant Kernel</h3>
            <p>Lead or support the annual popcorn fundraiser: coordinate with council, manage orders and inventory, and help Scouts reach their goals.</p>
          </div>
          <div class="card card--stem">
            <h3>Committee Chair</h3>
            <p>Lead the pack committee, run the monthly meeting, and make sure the pack has the support, planning and resources it needs.</p>
          </div>
          <div class="card card--stem">
            <h3>Co-Cubmaster</h3>
            <p>Share leadership of the pack program with the Cubmaster: be the first to events, plan the schedule, and lead pack meetings and activities.</p>
          </div>
          <div class="card card--stem">
            <h3>Pack Trainer</h3>
            <p>Make sure leaders and committee members complete required training, track training status, and help new volunteers get started.</p>
          </div>
          <div class="card card--stem">
            <h3>Assistant Treasurer</h3>
            <p>Provide continuity and oversight by supporting the Treasurer with records, payments, reimbursements and financial reporting.</p>
          </div>
          <div class="card card--stem">
            <h3>Advancement Coordinator</h3>
            <p>Enter advancements into Scoutbook, order awards from council, and organize award distribution.</p>
          </div>
          <div class="card card--stem">
            <h3>Pinewood Derby Coordinator</h3>
            <p>Plan and run the pack's Pinewood Derby: car registration and rules, the race itself, track and timing equipment, volunteers and awards.</p>
          </div>
          <div class="card card--stem">
            <h3>Activity volunteers</h3>
            <p>Help lead and organize special events through the year: camping, hiking, service projects, Blue and Gold, community events and more.</p>
          </div>
        </div>

        <div class="callout" style="margin-top:1.6rem">
          <p><strong>Interested, or just curious what a role involves?</strong> Contact Nicole Howard, Co-Cubmaster, at
             <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>, or grab any leader on a Monday night.
             Saying "tell me more" does not commit you to anything.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" data-until="2026-10-26">
  <div class="wrap">
    <div class="bigevent" id="fallevent" data-until="2026-10-26">
      <span class="eyebrow">Monday October 26, instead of the usual pack meeting</span>
      <h2>Family Fall Event at Cedar Creek Produce</h2>
      <p class="lede" style="max-width:70ch">The October pack meeting moves to the farm. Pumpkins, hay,
         dinner from the concession stand, and the whole family is invited. Come any time between 5:30
         and 7:30, stay as long as you like.</p>

      <div class="grid grid--2" style="align-items:start;margin-top:1.5rem">
        <div>
          <div class="bigevent__meta">
            <div><span class="k">When</span><span class="v">5:30 to 7:30 PM<small>Show up any time in that window. Not a sit down start.</small></span></div>
            <div><span class="k">Where</span><span class="v">Cedar Creek Produce<small>11709 Clay Street, Leo, IN 46765</small></span></div>
            <div><span class="k">Who</span><span class="v">Pack and family members<small>Bring the whole family. This one is not open to the public.</small></span></div>
            <div><span class="k">Bring</span><span class="v">Money for dinner<small>Concessions are cash and carry, see the menu</small></span></div>
          </div>
          <div class="alert" style="margin-top:1.4rem">
            <p><strong>Different time, different place.</strong> This is 5:30, not 6:30, and it is at the
               farm on Clay Street, not the church. It replaces the October 26 pack meeting.</p>
          </div>
          <div class="btn-row" style="margin-top:1.2rem">
            <a class="btn btn--primary" href="https://maps.google.com/?q=11709+Clay+St,+Leo,+IN+46765">Get directions</a>
          </div>
        </div>
        <div>
          <h3 style="margin-top:0">Dinner and concessions</h3>
          <div class="table-scroll" style="margin-top:.8rem">
            <table class="rota">
              <thead><tr><th>Item</th><th>Price</th></tr></thead>
              <tbody>
                <tr><td>Hot dog</td><td>$3.00</td></tr>
                <tr><td>Chili dog</td><td>$4.00</td></tr>
                <tr><td>Bowl of chili</td><td>$4.00</td></tr>
                <tr><td>Walking taco</td><td>$3.50</td></tr>
                <tr><td>Pumpkin muffin</td><td>$2.00</td></tr>
                <tr><td>Popcorn</td><td>$1.00</td></tr>
                <tr><td>Chips</td><td>$1.00</td></tr>
                <tr><td>Drinks</td><td>$1.00</td></tr>
              </tbody>
            </table>
          </div>
          <p class="muted" style="margin-top:.9rem"><strong>Allergy note.</strong> The chili and the pumpkin
             muffins are home made by a pack family, not commercially produced. The chili contains beef,
             onion, pinto and red beans, tomato, beef broth, <strong>honey</strong> and spices. The muffins
             contain flour, sugar, squash, oil, <strong>eggs</strong>, cinnamon, nutmeg, allspice, baking soda
             and salt. Honey means the chili is not for children under one year old.</p>
        </div>
      </div>

      <div class="grid grid--2" style="margin-top:2rem;align-items:start">
        <figure class="widebill" style="margin:0">
          <a href="images/family-fall-event-2026-10-26.jpg">
            <img src="images/family-fall-event-2026-10-26.jpg" width="1024" height="1536" loading="lazy" alt="Pack 3049 Family Fall Event at Cedar Creek Produce, 11709 Clay Street, Leo, Indiana 46765. Monday October 26, 5:30 to 7:30 PM, show up any time in that time frame. Bring the family. The event is for pack and family members only. There will be dinner and concessions, so bring money.">
          </a>
          <figcaption>The flyer</figcaption>
        </figure>
        <figure class="widebill" style="margin:0">
          <a href="images/family-fall-event-concessions-2026.jpg">
            <img src="images/family-fall-event-concessions-2026.jpg" width="1035" height="1600" loading="lazy" alt="Concessions menu. Hot dog 3 dollars, chili dog 4 dollars, bowl of chili 4 dollars, walking taco 3 dollars 50, pumpkin muffin 2 dollars, popcorn 1 dollar, chips 1 dollar, drinks 1 dollar. Notice: the pumpkin muffins and chili are home produced and processed and the production area has not been inspected by the state department of health, not for resale. Pumpkin muffins contain flour, sugar, squash, oil, eggs, water, cinnamon, nutmeg, allspice, baking soda, salt. Chili contains beef, onion, pinto beans, red beans, tomato, beef broth, honey, spices.">
          </a>
          <figcaption>The menu</figcaption>
        </figure>
      </div>

      <div class="btn-row" style="margin-top:1.5rem">
        <a class="btn btn--solid" href="calendar.html">See the full calendar</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="council-extras" data-until="2027-03-14">
  <div class="wrap">
    <span class="eyebrow">Optional, from the council</span>
    <h2>Extra Scouting this winter, for families who want more</h2>
    <p class="lede" style="max-width:72ch">The Anthony Wayne Area Council runs a few programs of its own over the
       winter. <strong>These are not Pack 3049 events and nobody is expected to go.</strong> Our Monday den and pack
       meetings carry on as usual. If your family is looking for a little more Scouting, here are the options. Sign up
       with the council or the host directly, not through the pack.</p>

    <div class="grid grid--3" style="align-items:start;margin-top:1.4rem">
      <div class="card" data-until="2026-12-20">
        <span class="evt-optional">Council event, optional</span>
        <h3>Christmas at Camp</h3>
        <p><strong>Holiday light drive thru and activities</strong> at the council camp: December 11 and 12, and
           December 18 and 19, 6:30 to 9:30 PM. Free will donations, and the money supports youth programs in
           Northeast Indiana.</p>
        <p>Free hot cocoa and dazzling lights. <strong>Santa Night</strong> on December 12 and 19, <strong>model
           trains</strong> all four nights, and a <strong>Silent Night</strong> drive thru only evening on December 20.</p>
        <p>Anthony Wayne Scout Reservation, 2282 W 500 S, Pleasant Lake, IN 46779.</p>
        <p><a href="https://scoutingevent.com/157">Council calendar</a></p>
      </div>
      <div class="card" data-until="2027-01-09">
        <span class="evt-optional">Council event, optional</span>
        <h3>Pinewood Derby Car Cut Workshop</h3>
        <p><strong>Saturday, January 9, starting at 9:00 AM</strong> at the AWAC Training Center, 8315 W Jefferson Blvd,
           Fort Wayne.</p>
        <p>Council volunteers bring the saws and sanders and help Scouts with design ideas, rough cuts and basic
           shaping, with tips on finishing, paint, wheels and weights. A good option if you do not have tools at home.
           Our own pack Pinewood Derby is in the spring; this is just a head start on the car.</p>
        <p><a href="https://scoutingevent.com/?OrgKey=BSA157&amp;calendarID=709115">Council listing for the workshop</a></p>
      </div>
      <div class="card" data-until="2027-03-14">
        <span class="evt-optional">Optional family outing</span>
        <h3>Scout Family Nights with the Komets</h3>
        <p><strong>Sunday, January 31</strong> and <strong>Sunday, March 14</strong> (against the Kansas City Mavericks),
           5:00 PM at the Allen County War Memorial Coliseum. Doors open at 3:45. Pick one night or come to both.</p>
        <p>Discounted tickets for Scouts and their families: $14 upper arena, $11 fan zone, $8 upper deck, plus taxes
           and fees. A limited edition Komets Scout patch comes free with each Scout ticket, and there is an open skate
           for all fans after the game, so bring your skates.</p>
        <p>Order online, or mention the Scout Night offer at the Memorial Coliseum ticket office.</p>
        <p><a href="https://komets.com/scout-nights">Komets Scout Night tickets</a></p>
      </div>
    </div>
    <p class="muted" style="margin-top:1.2rem">All of these are also on the <a href="calendar.html">schedule page</a>, marked
       "Council event, optional" so they are easy to tell apart from pack events.</p>
  </div>
</section>

<section class="section" data-until="2026-10-25">
  <div class="wrap">
    <div class="bigevent" id="fallfest" data-until="2026-10-25">
      <span class="eyebrow">Saturday October 24 and Sunday October 25</span>
      <h2>Fall Festival and free Cub camping at CCLT</h2>
      <p class="lede" style="max-width:70ch">Pleasant Lake Montessori School, Pack 3651 and the Anthony
         Wayne Area Council are putting on a festival day at camp, and the camping that night is
         <strong>free for every AWAC pack</strong>. That includes us.</p>

      <figure class="widebill">
        <a href="images/cclt-fall-festival-2026.jpg">
          <img src="images/cclt-fall-festival-2026.jpg" width="1496" height="492" loading="lazy" alt="Fall Festival and Free Cub Camping Weekend at CCLT. Join Pleasant Lake Montessori School, Pack 3651, and the Anthony Wayne Area Council for a 5k Fun Run, a day of festival games and activities, and an opportunity to camp out at CCLT. Signs point to a fun run, games and activities, and a camp out.">
        </a>
        <figcaption>Tap the flyer to open it full size</figcaption>
      </figure>

      <h3 style="margin-top:2.25rem">Fall Festival, Saturday 10:00 AM to 2:00 PM</h3>
      <div class="grid grid--2" style="align-items:start">
        <div>
          <ul class="checklist checklist--yes">
            <li><strong>Carnival games and food</strong>, classic games and autumn treats</li>
            <li><strong>Archery, fishing and slingshots</strong></li>
            <li><strong>Bounce houses</strong></li>
            <li><strong>Silent auction</strong>, prizes and local goods</li>
          </ul>
        </div>
        <div>
          <div class="bigevent__meta" style="margin-top:0">
            <div><span class="k">Where</span><span class="v">Camp Chief Little Turtle<small>2282 S 500 E, Pleasant Lake, IN 46779</small></span></div>
            <div><span class="k">Cost</span><span class="v">Free<small>The festival and the camping are free for AWAC packs</small></span></div>
          </div>
          <div class="btn-row" style="margin-top:1.2rem">
            <a class="btn btn--primary" href="https://maps.google.com/?q=2282+S+500+E,+Pleasant+Lake,+IN+46779">Get directions</a>
          </div>
        </div>
      </div>

      <h3 style="margin-top:2.5rem">Stay the night, Saturday 3:00 PM to Sunday 11:00 AM</h3>
      <div class="grid grid--2" style="align-items:start">
        <div>
          <div class="bigevent__meta">
            <div><span class="k">Check in</span><span class="v">From 3:00 PM at Admin<small>Not before. Head to the Admin building first.</small></span></div>
            <div><span class="k">Campsites</span><span class="v">First come, first served<small>No reservations, so earlier is better</small></span></div>
            <div><span class="k">Out by</span><span class="v">11:00 AM Sunday</span></div>
          </div>
        </div>
        <div>
          <div class="callout">
            <p><strong>Bring everything.</strong> Packs and families provide all their own meals and all
               their own equipment. Tents, bedding, food, cooking gear, the lot. Nothing is provided and
               there is no dining hall for this one.</p>
          </div>
          <p class="muted">If your Scout has never camped with the pack, this is a good first one. It is
             one night, it is free, and it is on a camp they will already know from summer.</p>
        </div>
      </div>

      <h3 style="margin-top:2.5rem">Family Fun Run, Saturday morning</h3>
      <div class="bigevent__meta">
        <div><span class="k">Registration</span><span class="v">8:00 AM</span></div>
        <div><span class="k">Start</span><span class="v">9:00 AM<small>A 5k, before the festival opens</small></span></div>
        <div><span class="k">Cost</span><span class="v">$5 a child, $10 an adult<small>This one is not free, unlike the rest of the day</small></span></div>
      </div>

      <div class="btn-row" style="margin-top:1.75rem">
        <a class="btn btn--solid" href="camp.html">About Camp Chief Little Turtle</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="facts">
      <div class="fact"><div class="fact__num">78</div><div class="fact__label">Scouts in the pack</div></div>
      <div class="fact"><div class="fact__num">6</div><div class="fact__label">Dens, kindergarten to 5th grade</div></div>
      <div class="fact"><div class="fact__num">90+</div><div class="fact__label">Years serving Leo families</div></div>
      <div class="fact"><div class="fact__num">#1</div><div class="fact__label">Largest pack in northern Indiana</div></div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <div class="grid grid--2">
      <div>
        <h2>What Cub Scouts actually looks like</h2>
        <p>Most weeks your Scout meets with their den, a small group of kids in the same grade. They build something, play a purposeful game, learn a skill, and work on an adventure toward their rank. It takes about an hour.</p>
        <p>Once a month the whole pack gets together with families for a pack meeting: skits, awards, a theme, and a lot of noise. Between those, we hike, camp, race cars, tour the fire station, launch water rockets, and hand out more than a few pies to the face.</p>
        <p>Scouting is a family program. Parents are not dropping kids off and leaving. You will be right there, and that is most of the point.</p>
        <p><a class="btn btn--solid" href="join.html">How to get started</a></p>
      </div>
      <div>
        <div class="card card--accent">
          <h3>Where and when we meet</h3>
          <p><strong>Den meetings:</strong> Mondays, 6:30 to 7:30 PM<br>
          <strong>Pack meetings:</strong> one Monday a month, 6:30 to 8:00 PM<br>
          <strong>Committee meetings:</strong> Thursdays at 7:00 PM, all adults welcome</p>
          <p><strong><a href="https://cedarcreekchurch.com">Cedar Creek Church</a></strong><br>
          12606 Leo Road, Fort Wayne, IN 46845</p>
          <p class="muted">Dens usually meet two to three times a month. The pack takes off for school breaks and most holidays.</p>
          <p><a href="https://maps.google.com/?q=12606+Leo+Rd,+Fort+Wayne,+IN+46845">Open in maps</a></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">Six ranks, six years</span>
    <h2>Find your den</h2>
    <p class="muted">Every Scout joins the den that matches the grade they are entering. Each rank has its own handbook, its own adventures, and its own patch to sew on.</p>
    <div class="patch-row">
      <figure class="patch">
        <div class="patch__disc" style="--rank:#f2a516"><svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><circle cx="13" cy="17" r="5"/><circle cx="23" cy="12" r="5.4"/><circle cx="33" cy="16" r="4.8"/><circle cx="40" cy="26" r="4"/><path d="M23 22c-6.5 0-12 5.4-12 11 0 4 3 6.4 6.4 6.4 2.2 0 3.4-1.1 5.6-1.1s3.4 1.1 5.6 1.1c3.4 0 6.4-2.4 6.4-6.4 0-5.6-5.5-11-12-11z"/></svg></div>
        <span class="patch__grade">Kindergarten</span>
        <div class="patch__name">Lions</div>
        <p class="patch__note">Short meetings, a grown up at every one, and a whole lot of firsts.</p>
      </figure>
      <figure class="patch">
        <div class="patch__disc" style="--rank:#ef6c1a"><svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><circle cx="13" cy="17" r="5"/><circle cx="23" cy="12" r="5.4"/><circle cx="33" cy="16" r="4.8"/><circle cx="40" cy="26" r="4"/><path d="M23 22c-6.5 0-12 5.4-12 11 0 4 3 6.4 6.4 6.4 2.2 0 3.4-1.1 5.6-1.1s3.4 1.1 5.6 1.1c3.4 0 6.4-2.4 6.4-6.4 0-5.6-5.5-11-12-11z"/></svg></div>
        <span class="patch__grade">1st grade</span>
        <div class="patch__name">Tigers</div>
        <p class="patch__note">Exploring the neighborhood and meeting the people who run it.</p>
      </figure>
      <figure class="patch">
        <div class="patch__disc" style="--rank:#cf3a2c"><svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><circle cx="13" cy="17" r="5"/><circle cx="23" cy="12" r="5.4"/><circle cx="33" cy="16" r="4.8"/><circle cx="40" cy="26" r="4"/><path d="M23 22c-6.5 0-12 5.4-12 11 0 4 3 6.4 6.4 6.4 2.2 0 3.4-1.1 5.6-1.1s3.4 1.1 5.6 1.1c3.4 0 6.4-2.4 6.4-6.4 0-5.6-5.5-11-12-11z"/></svg></div>
        <span class="patch__grade">2nd grade</span>
        <div class="patch__name">Wolves</div>
        <p class="patch__note">Outdoor skills, and the first real taste of doing it themselves.</p>
      </figure>
      <figure class="patch">
        <div class="patch__disc" style="--rank:#2e7fb8"><svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><circle cx="13" cy="17" r="5"/><circle cx="23" cy="12" r="5.4"/><circle cx="33" cy="16" r="4.8"/><circle cx="40" cy="26" r="4"/><path d="M23 22c-6.5 0-12 5.4-12 11 0 4 3 6.4 6.4 6.4 2.2 0 3.4-1.1 5.6-1.1s3.4 1.1 5.6 1.1c3.4 0 6.4-2.4 6.4-6.4 0-5.6-5.5-11-12-11z"/></svg></div>
        <span class="patch__grade">3rd grade</span>
        <div class="patch__name">Bears</div>
        <p class="patch__note">Tools, camp cooking, critters. Bears run the pumpkin contest.</p>
      </figure>
      <figure class="patch">
        <div class="patch__disc" style="--rank:#3f8f5f"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 8 4 39h40z" fill="#fff"/><path d="M24 21 15.5 39h17z" fill="#0b1c14" opacity=".38"/></svg></div>
        <span class="patch__grade">4th grade</span>
        <div class="patch__name">Webelos</div>
        <p class="patch__note">Camping gets serious and Scouts start running things themselves.</p>
      </figure>
      <figure class="patch">
        <div class="patch__disc" style="--rank:#1a4530"><svg viewBox="0 0 48 48" fill="#fff" aria-hidden="true"><path d="M6 21h22v-8l14 11-14 11v-8H6z"/><circle cx="12" cy="9" r="2.6"/><circle cx="21" cy="6" r="2.1"/><circle cx="12" cy="39" r="2.6"/><circle cx="21" cy="42" r="2.1"/></svg></div>
        <span class="patch__grade">5th grade</span>
        <div class="patch__name">Arrow of Light</div>
        <p class="patch__note">The highest Cub Scout rank, and the bridge into a Scouts BSA troop.</p>
      </figure>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">Science by way of getting filthy</span>
    <h2>The STEM is the fun part</h2>
    <p class="muted" style="max-width:62ch">Nobody in this pack calls it STEM. They call it launching a bottle rocket over the parking lot, or figuring out why the fast car is fast. Same thing.</p>
    <div class="grid grid--3">
      <div class="card card--stem">
        <h3>Water rockets and launch day</h3>
        <p>Air pressure, fins, water volume, and a lot of arguing about whose design goes higher. Then they change one variable and try again. That is an experiment, and they never notice.</p>
      </div>
      <div class="card card--stem">
        <h3>Pinewood Derby physics</h3>
        <p>A block of pine, four wheels, and a hard cap on weight. Scouts learn about friction, mass, and center of gravity by losing a heat and figuring out why.</p>
      </div>
      <div class="card card--stem">
        <h3>Nature, up close</h3>
        <p>Tracks in the mud at Metea Park, water bugs in a creek, constellations from the campsite. Field science, done in the field.</p>
      </div>
      <div class="card card--stem">
        <h3>Build it and use it</h3>
        <p>Knots that hold, fires that light, a pocket knife used correctly, a meal cooked over coals. Practical engineering with immediate consequences.</p>
      </div>
      <div class="card card--stem">
        <h3>Nova awards</h3>
        <p>Scouting America's own STEM program. Scouts who want to go deeper earn Nova awards in science, technology, engineering, and math.</p>
      </div>
      <div class="card card--stem">
        <h3>Fix the thing that broke</h3>
        <p>Tents in the wind, a wheel that wobbles, a plan that fell apart at 9 PM. Troubleshooting under real pressure is the most underrated skill Scouting teaches.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--pine">
  <div class="wrap">
    <span class="eyebrow">The long game</span>
    <h2>What they actually walk away with</h2>
    <div class="grid grid--4" style="margin-top:1.75rem">
      <div class="card"><h3>Nerve</h3><p>Knocking on a stranger's door to sell popcorn is terrifying at seven. It is not at nine.</p></div>
      <div class="card"><h3>Leadership</h3><p>By Webelos they are running den meetings, teaching younger Scouts, and leading a flag ceremony in front of a hundred people.</p></div>
      <div class="card"><h3>Grit</h3><p>Rain on the campout. Losing the derby. Do Your Best is not a participation trophy, it is a standard you hold yourself to.</p></div>
      <div class="card"><h3>Service</h3><p>Food drives, park cleanups, flags on veterans' graves. Kids learn that a community is something you maintain.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">The calendar</span>
    <h2>A year in Pack 3049</h2>
    <div class="grid grid--4">
      <div class="card"><h3>Fall</h3><p>Recruitment night, the popcorn sale, a pack hike at Metea Park, the corn maze, and the fall carnival with the Bears' pumpkin contest.</p></div>
      <div class="card"><h3>Winter</h3><p>Pack camp-in at the church, the pie in the face pack meeting, crossover, and the Pinewood Derby.</p></div>
      <div class="card"><h3>Spring</h3><p>Blue and Gold banquet, rank advancement, service projects, and getting back outside the second the weather allows.</p></div>
      <div class="card"><h3>Summer</h3><p>Resident camp at Camp Chief Little Turtle, day camp, the Grabill Days parade, and pack picnics.</p></div>
    </div>
    <p class="center" style="margin-top:2rem"><a class="btn btn--solid" href="calendar.html">See the full calendar</a></p>
  </div>
</section>

<section class="section section--pine">
  <div class="narrow">
    <span class="eyebrow">What we say out loud</span>
    <h2>The Scout Oath</h2>
    <p class="oath">On my honor I will do my best<br>
    To do my duty to God and my country and to obey the Scout Law;<br>
    To help other people at all times;<br>
    To keep myself physically strong, mentally awake, and morally straight.</p>
    <h2 style="margin-top:2.5rem">The Scout Law</h2>
    <p>A Scout is trustworthy, loyal, helpful, friendly, courteous, kind, obedient, cheerful, thrifty, brave, clean, and reverent.</p>
    <h2 style="margin-top:2.5rem">The Cub Scout motto</h2>
    <p class="motto">Do Your Best.</p>
    <p class="muted">You will hear those three words constantly around here. It is the whole standard. Not win, not be the best. Just do your best.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="narrow center">
    <h2>Come see for yourself</h2>
    <p>New families are welcome any time of year, not just in the fall. Show up on a Monday, say hello, and let your kid try a den meeting before you decide anything. Call or text either Cubmaster with any question at all.</p>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
    <div class="btn-row">
      <a class="btn btn--primary" href="register.html">Register your Scout</a>
      <a class="btn btn--solid" href="calendar.html">See the calendar</a>
    </div>
  </div>
</section>
''',
)

# ---------------------------------------------------------------- JOIN
PAGES["join.html"] = (
    "Join Pack 3049 | Cub Scouts in Leo, Indiana",
    "How to join Cub Scout Pack 3049 in Leo, Indiana: who can join, when we meet, what it costs, and what to expect at your first meeting.",
    """
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Join us</span>
    <h1>So you're thinking about it</h1>
    <p class="lede">No experience required, from you or your Scout. Show up on a Monday and we will take it from there.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid grid--2">
      <div class="card card--accent">
        <h3>Who can join</h3>
        <p>Any child in kindergarten through 5th grade. Boys and girls both, in the same pack. Dens are organized by grade, and Cub Scouting is a family program, so siblings and parents are part of nearly everything we do.</p>
      </div>
      <div class="card card--accent">
        <h3>When we meet</h3>
        <p><strong>Mondays at 6:30 PM</strong> during the school year at <a href="https://cedarcreekchurch.com">Cedar Creek Church</a>, 12606 Leo Road, Fort Wayne, IN 46845. Dens meet two to three times a month, and the whole pack meets together once a month. We take school breaks and holidays off.</p>
      </div>
      <div class="card card--accent">
        <h3>What to wear the first time</h3>
        <p>Nothing special. Come in regular clothes. Once you have joined we will help you sort out the uniform, and the pack often has gently used shirts available before you buy anything new.</p>
      </div>
      <div class="card card--accent">
        <h3>Can we join mid year?</h3>
        <p>Yes. Most families join in August or September, but Scouts join in January, in March, and everywhere in between. Your Scout will catch up on adventures with their den.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">Three steps, that's it</span>
    <h2>How to join</h2>
    <div class="trail" style="margin-top:2.5rem">
      <div class="card"><h3>Come to a meeting</h3><p>Email us or just show up on a Monday at 6:30 PM. Meet the leaders, meet the other families, and let your Scout try a den meeting before committing to anything.</p></div>
      <div class="card"><h3>Register online</h3><p>The whole thing is one form on your phone, about five minutes, and nothing is due that day. <a href="register.html">Start the application here.</a></p></div>
      <div class="card"><h3>Get set up</h3><p>We will point you to the right handbook, the right den, the uniform, and our BAND app and Facebook group so you never miss an announcement.</p></div>
    </div>
    <div class="bigevent" id="kickoff" data-until="2026-08-24">
      <div class="flyer">
        <figure class="flyer__pin">
          <a href="images/scouting-kickoff-2026.jpg">
            <img src="images/scouting-kickoff-2026.jpg" width="1102" height="1427" alt="Pack 3049 Scouting Kick-Off flyer. A large Cub Scouts paw print holds four messages: Make an Impact, Grow Together, Create Memories, and Explore More. You are invited to the Scouting Kick-Off. Adventure, friendship, character, fun. Monday August 24, 6:30 to 8:00 PM at Riverside Gardens Park, 14701 Schwartz Rd, Grabill, IN 46741. Games and activities, Scout Shop, food and treats, meet leaders and families, and much more. Bring the whole family. Pack 3049, Leo, Indiana, with the Lion, Tiger, Wolf, Bear, Webelos, and Arrow of Light rank badges along the bottom.">
          </a>
          <figcaption class="flyer__cap">Tap the flyer to open it full size</figcaption>
        </figure>
        <div>
          <span class="eyebrow">You're invited</span>
          <h2>Scouting Kick-Off</h2>
          <p>Kick off a great year of Scouting with Pack 3049. Every Scout and every family is invited, and so is anyone who is simply curious. Come see what a year with us looks like, meet the leaders and the other families, and sign up on the spot if it feels right.</p>
          <div class="bigevent__meta">
            <div><span class="k">When</span><span class="v">Monday, August 24<small>6:30 to 8:00 PM</small></span></div>
            <div><span class="k">Where</span><span class="v">Riverside Gardens Park<small>14701 Schwartz Rd, Grabill, IN 46741</small></span></div>
          </div>
          <h3>What's there</h3>
          <ul class="checklist checklist--yes">
            <li>Games and activities</li>
            <li>Scout Shop on site</li>
            <li>Food and treats</li>
            <li>Meet leaders and families</li>
            <li>Sign up for the year</li>
            <li>And much more</li>
          </ul>
          <p><strong>Bring the whole family.</strong> Free to attend, and you can register that night.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="https://maps.google.com/?q=14701+Schwartz+Rd,+Grabill,+IN+46741">Get directions</a>
            <a class="btn btn--solid" href="register.html">Register your Scout</a>
          </div>
        </div>
      </div>
      <h3 style="margin-top:2rem">Questions? Contact us</h3>
      <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
    </div>
    <div class="callout callout--info" style="margin-top:1.75rem">
      <p><strong>Missed it? That is completely fine.</strong> The kick-off is our one big recruiting night of the year, but families join Pack 3049 in October, in January, and everywhere in between. Just <a href="contact.html">reach out</a> or come to a Monday meeting.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">The honest version</span>
    <h2>What it costs</h2>

    <div class="bigevent" style="margin-bottom:2.25rem">
      <div class="grid grid--2" style="align-items:center">
        <div>
          <div class="fact__num" style="font-size:clamp(3rem,2rem+4vw,4.6rem)">$100</div>
          <p style="font-size:1.15rem;margin-top:.4rem"><strong>Per Scout, per year.</strong> Registration in Pack 3049 for the membership year, August through April. Every family pays this, and popcorn does not cover it.</p>
          <ul class="checklist checklist--yes">
            <li><strong>Sibling discounts</strong> for families with more than one Scout</li>
            <li><strong>Leader discounts</strong> for registered adult volunteers</li>
            <li>Financial assistance whenever a family needs it</li>
          </ul>
        </div>
        <div>
          <div class="card">
            <h3>What $100 a year actually buys</h3>
            <p>Roughly <strong>30 meetings and events</strong> between August and May, plus everything the pack hands out along the way. That works out to <strong>under $3 a week</strong> during the school year.</p>
            <p class="muted">A season of most youth sports costs more than that, runs three months instead of ten, and does not include a campout.</p>
          </div>
        </div>
      </div>
    </div>

    <h3>Where the money goes</h3>
    <p>We would rather show you than ask you to trust us. Here is every piece of it.</p>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">Where Cub Scout money goes</caption>
        <thead><tr><th scope="col">Where it goes</th><th scope="col">Amount</th><th scope="col">What it pays for</th></tr></thead>
        <tbody>
          <tr><td>Scouting America national registration</td><td>$85 per year</td><td>National membership, liability insurance, and program support. This is not ours and we cannot discount it.</td></tr>
          <tr><td>Anthony Wayne Area Council fee</td><td>Set each year by council</td><td>Local camps, leader training, district events, and the Scout Shop</td></tr>
          <tr><td><em>Scout Life</em> magazine</td><td>$15 per year, optional</td><td>The Scout magazine, mailed to your house</td></tr>
          <tr><td><strong>Everything the pack does</strong></td><td><strong>Covered by popcorn</strong></td><td>Rank badges and adventure loops, the neckerchief slide every Scout gets at Blue and Gold, the haunted corn maze, pinewood derby cars, craft and activity supplies, campfire wood, pack camping gear, awards, and the Blue and Gold banquet itself</td></tr>
          <tr><td>Uniform</td><td>One time, then it lasts</td><td>Shirt, neckerchief, slide, and handbook from the Scout Shop. Ask us first, the pack usually has used shirts to hand down.</td></tr>
        </tbody>
      </table>
    </div>

    <div class="alert">
      <h3>The part nobody tells you</h3>
      <p><strong>The pack loses money on every registration.</strong> Look at that table again: the $85 national fee plus the council fee already adds up to more than the $100 you pay us, and that is before a single rank badge, derby car, or bag of marshmallows.</p>
      <p>Every award your Scout earns, every activity we run, and every slide handed out at Blue and Gold is paid for by <a href="popcorn.html">the popcorn sale</a>, not by your registration check. That is the whole reason we sell.</p>
    </div>

    <div class="callout">
      <p><strong>And most families do not pay the program cost out of pocket either.</strong> A Scout who reaches the pack sales goal has covered that $200 of programming, and one who sells $1,600 earns free summer camp at CCLT on top of it. Families who would rather not sell can take the buyout or the calendar fundraiser instead. <strong>The $100 registration is separate either way.</strong></p>
    </div>
    <div class="callout callout--info">
      <p><strong>Cost should never be the reason a kid misses out.</strong> Financial assistance is available, the conversation stays between you and a pack leader, and nobody else finds out. Just ask.</p>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <h2>The uniform</h2>
    <div class="grid grid--2">
      <div>
        <p>Cub Scouts wear two kinds of uniform. The <strong>Class A</strong> is the official blue Cub Scout shirt with the neckerchief and slide, worn for pack meetings, ceremonies, camp dinners, and anywhere we represent the pack in public. Lions through Bears wear the blue shirt. Webelos and Arrow of Light Scouts may move to the tan shirt.</p>
        <p>The <strong>Class B</strong> is simply a pack T shirt or any plain T shirt, worn for hikes, work days, camp activities, and most of what we do outdoors.</p>
        <p>Buy Class A pieces at the Anthony Wayne Scout Shop. Take your Scout with you so the shirt gets fitted, and ask us first, because the pack often has used shirts and neckerchiefs to pass along.</p>
      </div>
      <div class="card card--accent">
        <h3>Anthony Wayne Scout Shop</h3>
        <p>8315 W. Jefferson Boulevard<br>Fort Wayne, IN 46804</p>
        <p><a href="tel:+12604329593">(260) 432-9593</a></p>
        <p><strong>Hours:</strong><br>
        Monday to Friday, 8:30 AM to 5:00 PM<br>
        Saturday, 9:00 AM to 1:00 PM</p>
        <p class="muted">Same building as the council service center. Call ahead if you need a specific size or a rank specific item.</p>
        <p><a href="https://www.awac.org/">awac.org</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="narrow center">
    <h2>Still have questions?</h2>
    <p>The <a href="faq.html">parent FAQ</a> covers the ones we hear most. Anything else, call, text, or email either Co-Cubmaster.</p>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
  </div>
</section>
""".replace("{facebook}", FACEBOOK),
)

# ---------------------------------------------------------------- CALENDAR
PAGES["calendar.html"] = (
    'Calendar | Cub Scout Pack 3049',
    'The full Fall 2026 schedule for Cub Scout Pack 3049: den meetings, pack meetings, committee meetings, the Scouting Kick-Off, popcorn, parade, hike, and crossover, with dates, times, and locations.',
    r'''
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Calendar</span>
    <h1>Fall 2026, start to finish</h1>
    <p class="lede">Every den meeting, pack meeting, committee meeting, and event from August through the first meeting of the new year. Print it, screenshot it, put it on the fridge.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>The weekly rhythm</h2>
    <div class="grid grid--3">
      <div class="card card--accent">
        <h3>Den meetings</h3>
        <p><strong>Mondays, 6:30 to 7:30 PM</strong><br>Cedar Creek Church</p>
        <p class="muted">Your Scout's grade level group. Roughly one hour, two or three Mondays a month.</p>
      </div>
      <div class="card card--accent">
        <h3>Pack meetings</h3>
        <p><strong>One Monday a month, 6:30 to 7:30 or 8:00 PM</strong><br>Usually Cedar Creek Church</p>
        <p class="muted">Families come too. Awards, a theme, and a lot of noise. Some are offsite, so check the location.</p>
      </div>
      <div class="card card--accent">
        <h3>Committee meetings</h3>
        <p><strong>Thursdays, 7:00 PM</strong><br>Cedar Creek Church</p>
        <p class="muted">The pack leadership meeting, and <strong>always open to every parent</strong>. No
           title, invitation or reason needed. This is where the year actually gets planned, so if you have
           ever wondered why something works the way it does, this is the room to ask in.</p>
      </div>
    </div>
    <div class="callout callout--info">
      <p>Schedules move and weather happens. Changes go out through the <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a> and the <a href="https://www.facebook.com/groups/784285322261671">Facebook group</a> before they reach this page.</p>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">August 2026</span>
    <h2>August</h2>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">August 2026 schedule</caption>
        <thead><tr><th scope="col">Date</th><th scope="col">Time</th><th scope="col">Event</th><th scope="col">Where</th></tr></thead>
        <tbody>
          <tr data-date="2026-08-06"><td>Thu, Aug 6</td><td>4:15 PM</td><td>Cedarville kindergarten recruitment</td><td>Cedarville Elementary School</td></tr>
          <tr data-date="2026-08-10"><td>Mon, Aug 10</td><td>4:15 PM</td><td>Cedarville 1st to 3rd grade recruitment</td><td>Cedarville Elementary School</td></tr>
          <tr data-date="2026-08-20"><td>Thu, Aug 20</td><td>7:00 PM</td><td>August committee meeting <span class="muted">(pack leadership, open to all parents)</span></td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-08-24"><td><strong>Mon, Aug 24</strong></td><td><strong>6:30 to 8:00 PM</strong></td><td><strong>Scouting Kick-Off</strong><br>Registration, games, food, and the Scout Shop on site. Bring the whole family.</td><td>Riverside Gardens Park<br>14701 Schwartz Rd, Grabill</td></tr>
          <tr data-date="2026-08-26"><td>Wed, Aug 26</td><td>6:00 PM</td><td><strong>Popcorn delivery and sorting party</strong>, 339 cases broken down for the pack</td><td>Dan Noll's house</td></tr>
          <tr data-date="2026-08-31"><td>Mon, Aug 31</td><td>6:30 PM</td><td><strong>August pack meeting:</strong> Popcorn Kick-Off and water rockets<br><span class="evt-flag">Setup and cleanup: Arrow of Light</span></td><td>Cedar Creek Church<br>12606 Leo Rd, Fort Wayne</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">September 2026</span>
    <h2>September</h2>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">September 2026 schedule</caption>
        <thead><tr><th scope="col">Date</th><th scope="col">Time</th><th scope="col">Event</th><th scope="col">Where</th></tr></thead>
        <tbody>
          <tr data-date="2026-09-02"><td>Wed, Sep 2</td><td>6:00 to 8:30 PM</td><td><strong>Starter pack checkout party</strong>, pick up your Scout's $525 starter pack or stay and help build them</td><td>Dan Noll's house</td></tr>
          <tr data-date="2026-09-07"><td>Mon, Sep 7</td><td></td><td class="muted">No Cub Scouts, Labor Day</td><td></td></tr>
          <tr data-date="2026-09-10"><td>Thu, Sep 10</td><td>All day</td><td><strong>Grabill Days</strong>, pack popcorn booth open all day. Popcorn pickup 6:00 to 9:00 PM, signed out on the official sheet.</td><td>In front of Grabill Veterinary Clinic<br>13328 Main Street, Grabill</td></tr>
          <tr data-date="2026-09-11"><td>Fri, Sep 11</td><td>All day</td><td><strong>Grabill Days</strong>, booth open all day. Popcorn pickup 6:00 to 9:00 PM.</td><td>In front of Grabill Veterinary Clinic</td></tr>
          <tr data-date="2026-09-12"><td>Sat, Sep 12</td><td>Line up 9:30, steps off 10:00 AM</td><td><strong>Grabill Days parade.</strong> Pack 3049 was Purple 32, staging behind the softball diamonds.</td><td>Downtown Grabill</td></tr>
          <tr data-date="2026-09-12"><td>Sat, Sep 12</td><td>After the parade to close</td><td><strong>Grabill Days</strong>, booth reopens after the parade and runs until the fair closes at 9:00 PM. Pickup available too.</td><td>In front of Grabill Veterinary Clinic</td></tr>
          <tr data-date="2026-09-14"><td>Mon, Sep 14</td><td></td><td class="muted">No Cub Scouts, EACS in-service day</td><td></td></tr>
          <tr data-date="2026-09-17"><td>Thu, Sep 17</td><td>7:00 PM</td><td>September committee meeting, <span class="muted">moved a week so families could sell at Grabill Days</span></td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-09-21"><td>Mon, Sep 21</td><td>6:30 PM</td><td><strong>1st den meeting:</strong> Bobcat adventure</td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-09-25"><td>Fri, Sep 25 to Sun, Sep 27</td><td>Fri 5 to 9, Sat 9 to 9, Sun 11 to 8</td><td><strong>Power Up with Scouting</strong>, council recruiting weekend. $10 a person. <a href="https://scoutingevent.com/?OrgKey=BSA157&amp;calendarID=706339">Details</a></td><td>Power Up Action Park<br>5310 Merchandise Drive, Fort Wayne</td></tr>
          <tr data-date="2026-09-25"><td>Fri, Sep 25</td><td></td><td><strong>Mountain Munch resupply</strong> picked up. Back in stock at the Monday meeting. Jalapeno Cheese has no restock date.</td><td></td></tr>
          <tr data-date="2026-09-28"><td>Mon, Sep 28</td><td>6:30 to 7:30 PM</td><td><strong>September pack meeting:</strong> Safety Day and bike rodeo, with the Leo-Grabill firefighters. Bring a bike and a helmet. <strong>Moved from Safety Village.</strong></td><td>Cedar Creek Church<br>12606 Leo Road, Fort Wayne</td></tr>
          <tr data-date="2026-09-28"><td>Mon, Sep 28</td><td>6:30 PM</td><td><strong>Bobcat Adventure form due</strong>, bring the completed sheet or send your den leader a photo. <a href="index.html#bobcat">What to finish at home</a></td><td>Cedar Creek Church</td></tr>
        </tbody>
      </table>
    </div>
    <p class="muted">Bring a bike and a helmet to the September pack meeting.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">October 2026</span>
    <h2>October</h2>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">October 2026 schedule</caption>
        <thead><tr><th scope="col">Date</th><th scope="col">Time</th><th scope="col">Event</th><th scope="col">Where</th></tr></thead>
        <tbody>
          <tr data-date="2026-10-05"><td>Mon, Oct 5</td><td><strong>6:00 to 7:00 PM</strong></td><td><strong>2nd den meeting:</strong> fall hike, The Great Outdoors. <strong>Starts half an hour early.</strong> Meet at the pavilion by the playground. <strong>Do not pay at the gate</strong>, the pack is covering entry. Bring the six essentials.</td><td>Metea County Park<br>8401 Union Chapel Rd, Fort Wayne</td></tr>
          <tr data-date="2026-10-08"><td>Thu, Oct 8</td><td>7:00 PM</td><td>October committee meeting</td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-10-12"><td>Mon, Oct 12</td><td></td><td class="muted">No Cub Scouts, fall break</td><td></td></tr>
          <tr data-date="2026-10-19"><td>Mon, Oct 19</td><td>6:30 to 7:40 PM</td><td><strong>3rd den meeting: Fitness Fun Day.</strong> Four ten minute stations, nutrition, hygiene, fitness and healthy minds, every den rotates through all four. Class B. <a href="index.html#fitness">Rotation schedule</a></td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-10-19"><td>Mon, Oct 19</td><td>At the meeting</td><td><strong>Popcorn swap and last return night.</strong> Bring back what is not selling, take what you need. This is the last Monday unsold popcorn can go back to council.</td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-10-23"><td>Fri, Oct 23</td><td>Noon</td><td><strong>Council popcorn return deadline.</strong> The pack's unsold product goes back to council. Anything not returned by the Oct 19 meeting is the pack's to pay for.</td><td>Council</td></tr>
          <tr data-date="2026-10-24"><td>Sat, Oct 24</td><td>8:00 AM</td><td><strong>Family Fun Run</strong> at CCLT, 5k. Registration 8:00, start 9:00. $5 a child, $10 an adult.</td><td>Camp Chief Little Turtle</td></tr>
          <tr data-date="2026-10-24"><td>Sat, Oct 24</td><td>10:00 AM to 2:00 PM</td><td><strong>Fall Festival</strong> at CCLT: carnival games, archery, fishing, slingshots, bounce houses and a silent auction. Free for AWAC packs. <a href="index.html#fallfest">Details</a></td><td>Camp Chief Little Turtle</td></tr>
          <tr data-date="2026-10-24"><td>Sat, Oct 24</td><td>3:00 PM</td><td><strong>Free pack camping</strong> at CCLT through Sunday 11:00 AM. Check in at Admin from 3:00. First come, first served, and families bring all their own meals and gear.</td><td>Camp Chief Little Turtle</td></tr>
          <tr data-date="2026-10-26"><td>Mon, Oct 26</td><td><strong>5:30 to 7:30 PM</strong></td><td><strong>October pack meeting: Family Fall Event.</strong> Come any time in the window. Pack and family members only. Dinner and concessions on site, bring money. <strong>Earlier than usual and not at the church.</strong> <a href="index.html#fallevent">Menu and details</a></td><td>Cedar Creek Produce<br>11709 Clay St, Leo, IN 46765</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout">
      <p><strong>Popcorn return day is Friday, October 23.</strong> Unsold product goes back to council by noon, so get anything you are not going to sell to the popcorn kernel before then.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">November 2026</span>
    <h2>November</h2>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">November 2026 schedule</caption>
        <thead><tr><th scope="col">Date</th><th scope="col">Time</th><th scope="col">Event</th><th scope="col">Where</th></tr></thead>
        <tbody>
          <tr data-date="2026-11-02"><td>Mon, Nov 2</td><td></td><td class="muted">No Cub Scouts, EACS in-service day</td><td></td></tr>
          <tr data-date="2026-11-05"><td>Thu, Nov 5</td><td>7:00 PM</td><td>November committee meeting</td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-11-09"><td>Mon, Nov 9</td><td>6:30 PM</td><td><strong>4th den meeting:</strong> Cubservation, conservation and community service with Metea County Park<br><span class="evt-flag">Popcorn swap as usual</span></td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-11-16"><td>Mon, Nov 16</td><td>6:30 PM</td><td><strong>5th den meeting:</strong> Flag Respect and Etiquette, flag ceremony and flag folding, then den time<br><span class="evt-flag">Popcorn swap as usual</span></td><td>Watch BAND for the location</td></tr>
          <tr data-date="2026-11-23"><td>Mon, Nov 23</td><td>6:30 PM</td><td><strong>November pack meeting:</strong> Monarch Butterfly Conservation (Champions for Nature) and the first word on the Pinewood Derby<br><span class="evt-flag">Setup and cleanup: Wolves. Flag ceremony: Bears.</span></td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-11-23"><td>Mon, Nov 23</td><td></td><td><strong>Last day of the popcorn sale.</strong> Final swap and turn-in at the pack meeting.</td><td>Cedar Creek Church</td></tr>
          <tr data-date="2026-11-30"><td>Mon, Nov 30</td><td></td><td class="muted">No Cub Scouts, extended Thanksgiving break. A den may use the night to catch up on adventures; your den leader will say.</td><td></td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout">
      <p><strong>The popcorn sale ends Wednesday, November 25.</strong> All money and order forms are due. See the <a href="popcorn.html">popcorn page</a>.</p>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">December 2026 to March 2027</span>
    <h2>December, then the break</h2>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">December 2026 to March 2027 schedule</caption>
        <thead><tr><th scope="col">Date</th><th scope="col">Time</th><th scope="col">Event</th><th scope="col">Where</th></tr></thead>
        <tbody>
          <tr data-date="2026-12-01"><td>Tue, Dec 1</td><td></td><td class="muted">Original popcorn settle up deadline. The council granted an extension: the new deadline is <strong>Monday, December 7</strong>.</td><td></td></tr>
          <tr data-date="2026-12-03"><td>Thu, Dec 3</td><td>7:00 PM</td><td>December committee meeting</td><td>Cedar Creek Church</td></tr>
          <tr class="optional" data-date="2026-12-04"><td>Fri, Dec 4 to Sat, Dec 5</td><td></td><td><span class="evt-optional">Council event, optional</span><strong>Christmas at Camp</strong> craft bazaar. Not a pack outing.</td><td>Anthony Wayne Scout Reservation<br>2282 W 500 S, Pleasant Lake</td></tr>
          <tr data-date="2026-12-07"><td>Mon, Dec 7</td><td>6:30 PM</td><td><strong>6th den meeting:</strong> Camping Essentials. Three 10 minute stations: knot tying, tent setup race, s'mores and fire safety (adults run the fire). Then den work. <a href="index.html#camping-plan">Station plan</a><br><span class="evt-flag">Popcorn settle up deadline: one check per family to "Pack 3049," Scout's name on the memo line.</span></td><td>Cedar Creek Church</td></tr>
          <tr class="optional" data-date="2026-12-11"><td>Fri, Dec 11 and Sat, Dec 12</td><td>6:30 to 9:30 PM</td><td><span class="evt-optional">Council event, optional</span><strong>Christmas at Camp</strong>, holiday light drive thru and activities. Free will donations, free hot cocoa, model trains, and Santa Night on Saturday. Not a pack outing; families go on their own.</td><td>Anthony Wayne Scout Reservation<br>2282 W 500 S, Pleasant Lake</td></tr>
          <tr data-date="2026-12-14"><td>Mon, Dec 14</td><td>6:30 PM</td><td><strong>Crossover and Awards Ceremony</strong> (December pack meeting): Arrow of Light crossover and awards. Our two kayaks for Camp Chief Little Turtle will be on display. <a href="kayaks.html">About the gift</a> Dress your best in Class A uniforms; grandparents and family are welcome.<br><span class="evt-flag">Setup and cleanup: Lions. Flag ceremony: Arrow of Light.</span></td><td>Cedar Creek Church</td></tr>
          <tr class="optional" data-date="2026-12-18"><td>Fri, Dec 18 and Sat, Dec 19</td><td>6:30 to 9:30 PM</td><td><span class="evt-optional">Council event, optional</span><strong>Christmas at Camp</strong>, holiday light drive thru and activities. Model trains, and Santa Night on Saturday.</td><td>Anthony Wayne Scout Reservation</td></tr>
          <tr class="optional" data-date="2026-12-20"><td>Sun, Dec 20</td><td></td><td><span class="evt-optional">Council event, optional</span><strong>Christmas at Camp: Silent Night</strong>, drive thru only.</td><td>Anthony Wayne Scout Reservation</td></tr>
          <tr data-date="2026-12-21"><td>Mon, Dec 21</td><td></td><td class="muted">No Cub Scouts, winter break</td><td></td></tr>
          <tr data-date="2026-12-28"><td>Mon, Dec 28</td><td></td><td class="muted">No Cub Scouts, winter break</td><td></td></tr>
          <tr data-date="2027-01-04"><td>Mon, Jan 4</td><td></td><td class="muted">No Cub Scouts, winter break</td><td></td></tr>
          <tr class="optional" data-date="2027-01-09"><td>Sat, Jan 9</td><td>Starts 9:00 AM</td><td><span class="evt-optional">Council event, optional</span><strong>Pinewood Derby Car Cut Workshop.</strong> Council volunteers with saws and sanders help Scouts rough cut and shape their car, plus tips on paint, wheels and weights. Handy if you do not have tools at home.</td><td>AWAC Training Center<br>8315 W Jefferson Blvd, Fort Wayne</td></tr>
          <tr data-date="2027-01-11"><td>Mon, Jan 11</td><td>6:30 PM</td><td><strong>First den meeting of the new year</strong></td><td>Cedar Creek Church</td></tr>
          <tr class="optional" data-date="2027-01-31"><td>Sun, Jan 31</td><td>5:00 PM</td><td><span class="evt-optional">Optional family outing</span><strong>Komets Scout Family Night #1.</strong> Discounted tickets for Scouts and families, a free Komets Scout patch with each Scout ticket, and an open skate after the game. <a href="https://komets.com/scout-nights">Tickets</a></td><td>Allen County War Memorial Coliseum</td></tr>
          <tr class="optional" data-date="2027-03-14"><td>Sun, Mar 14</td><td>5:00 PM</td><td><span class="evt-optional">Optional family outing</span><strong>Komets Scout Family Night #2</strong>, against the Kansas City Mavericks. Same Scout offer as January 31. <a href="https://komets.com/scout-nights">Tickets</a></td><td>Allen County War Memorial Coliseum</td></tr>
        </tbody>
      </table>
    </div>
    <div class="callout callout--info">
      <p><strong>About the rows marked "Council event, optional."</strong> The Anthony Wayne Area Council runs extra
         programs that any Cub Scout family may join. They are not Pack 3049 events, nobody is expected to attend,
         and they do not replace anything on our Monday schedule. They are listed here as options for families
         who want more Scouting than the pack calendar offers. Sign up and pay (if there is a fee) through the council
         directly at <a href="https://scoutingevent.com/157">scoutingevent.com/157</a>, not through the pack. Rows marked "Optional family outing" are run by the host, such as the Komets, and tickets come from them.</p>
    </div>
    <p class="muted">The spring calendar, including the Pinewood Derby and the Blue and Gold banquet, is published after the winter break.</p>
  </div>
</section>

<section class="section section--pine">
  <div class="wrap">
    <span class="eyebrow">Know before you go</span>
    <h2>Where everything happens</h2>
    <div class="grid grid--3">
      <div class="card">
        <h3>Cedar Creek Church</h3>
        <p>12606 Leo Road<br>Fort Wayne, IN 46845</p>
        <p class="muted">Our home church. Most den meetings, most pack meetings, and every committee meeting.</p>
        <p><a href="https://maps.google.com/?q=12606+Leo+Rd,+Fort+Wayne,+IN+46845">Directions</a></p>
      </div>
      <div class="card">
        <h3>Riverside Gardens Park</h3>
        <p>14701 Schwartz Road<br>Grabill, IN 46741</p>
        <p class="muted">The Scouting Kick-Off on August 24.</p>
        <p><a href="https://maps.google.com/?q=14701+Schwartz+Rd,+Grabill,+IN+46741">Directions</a></p>
      </div>
      <div class="card">
        <h3>Metea County Park</h3>
        <p>8401 Union Chapel Road<br>Fort Wayne, IN 46845</p>
        <p class="muted">The October 5 fall hike, 6:00 to 7:00 PM. Dress for the weather and the mud.</p>
        <p><a href="https://maps.google.com/?q=8401+Union+Chapel+Rd,+Fort+Wayne,+IN+46845">Directions</a></p>
      </div>
      <div class="card">
        <h3>Cedar Creek Produce</h3>
        <p>11709 Clay Street<br>Leo, IN 46765</p>
        <p class="muted">The October 26 Family Fall Event, 5:30 to 7:30 PM. Dinner and concessions, bring money.</p>
        <p><a href="https://maps.google.com/?q=11709+Clay+St,+Leo-Cedarville,+IN+46765">Directions</a></p>
      </div>
      <div class="card">
        <h3>Cedarville Elementary</h3>
        <p>12225 Hardisty Road<br>Fort Wayne, IN 46845</p>
        <p class="muted">Where our August recruitment visits happen. Not a regular meeting location.</p>
        <p><a href="https://maps.google.com/?q=12225+Hardisty+Rd,+Fort+Wayne,+IN+46845">Directions</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid grid--2">
      <div>
        <span class="eyebrow">Den duties this fall</span>
        <h2>Who is on deck</h2>
        <p>Every pack meeting needs a den to set up and tear down, and one to run the flag ceremony. It is a ten minute job and it teaches the Scouts more than you would expect.</p>
        <div class="rows">
          <div><span class="k">Aug 31</span><span class="v">Setup and cleanup: <strong>Arrow of Light</strong></span></div>
          <div><span class="k">Sep 28</span><span class="v">Safety Day and bike rodeo, at the church</span></div>
          <div><span class="k">Oct 26</span><span class="v">No assignment, offsite at Cedar Creek Produce</span></div>
          <div><span class="k">Nov 23</span><span class="v">Setup and cleanup: <strong>Wolves</strong><br>Flag ceremony: <strong>Bears</strong></span></div>
          <div><span class="k">Dec 14</span><span class="v">Setup and cleanup: <strong>Lions</strong><br>Flag ceremony: <strong>Arrow of Light</strong></span></div>
        </div>
      </div>
      <div>
        <span class="eyebrow">Mark these off</span>
        <h2>Mondays with no Cub Scouts</h2>
        <ul class="checklist">
          <li>September 7, Labor Day</li>
          <li>September 14, EACS in-service day</li>
          <li>October 12, fall break</li>
          <li>November 2, EACS in-service day</li>
          <li>November 30, extended Thanksgiving break</li>
          <li>December 21, winter break</li>
          <li>December 28, winter break</li>
          <li>January 4, winter break</li>
        </ul>
        <div class="callout callout--info">
          <p>Scouting picks back up <strong>Monday, January 11</strong> at 6:30 PM.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="narrow center">
    <h2>Never miss a change</h2>
    <p>Den leaders post reminders and last minute changes in the BAND app first. That is where a weather cancellation shows up.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="https://band.us/n/a8a0b4Jfwc2b5">Join us on BAND</a>
      <a class="btn btn--solid" href="https://www.facebook.com/groups/784285322261671">Facebook group</a>
    </div>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
  </div>
</section>
''',
)

# ---------------------------------------------------------------- POPCORN
PAGES["popcorn.html"] = (
    'Popcorn Fundraiser | Cub Scout Pack 3049',
    "How the Pack 3049 popcorn sale works: this season's dates, the full product list and prices, the four ways to sell, storefront shifts, Square card payments, free camp at $1,600, the Winner's Circle Club at $3,000, and a script for your Scout.",
    r'''
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Our one fundraiser</span>
    <h1>Popcorn pays for all of it</h1>
    <p class="lede">One sale, one season, and it funds nearly everything the pack does. Five straight years first in council. Here is exactly how it works.</p>
  </div>
</section>
<!-- POPCORN FINAL RESULTS. Shows once the settle up deadline has passed. -->
<section class="section pu" id="results" data-from="2026-12-08">
  <!-- Own copy of the .pu styles: the weekly update section above carries the same block but removes itself. -->
  <style>
    .pu .pu__head { display:flex; flex-wrap:wrap; align-items:baseline; justify-content:space-between; gap:.4rem 1.2rem; margin-bottom:1.2rem; }
    .pu .pu__asof { font-family:var(--mono); font-size:.72rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--ink-soft); }
    .pu .fact__num { font-size:2.1rem; }
    .pu .pu__goal { margin-top:1.8rem; background:var(--white); color:var(--ink); border:2.5px solid var(--pine-800); border-radius:var(--radius); box-shadow:0 5px 0 var(--pine-800); padding:1.2rem 1.3rem; }
    .pu .pu__goal h3 { margin:0 0 .3rem; }
    .pu .pu__goal p { margin:.2rem 0 0; }
    .pu .calc__bar { margin-top:1rem; }
    .pu .pu__cols { display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:1.2rem; margin-top:1.8rem; }
  </style>
  <div class="wrap">
    <div class="pu__head">
      <div>
        <span class="eyebrow">The 2026 sale is over</span>
        <h2 style="margin:0">How we finished</h2>
      </div>
      <span class="pu__asof">Final &middot; sale ended Monday, November 23</span>
    </div>
    <div class="facts">
      <div class="fact"><div class="fact__num">$61,327</div><div class="fact__label">sold, our second best year ever</div></div>
      <div class="fact"><div class="fact__num">37</div><div class="fact__label">families covered their Scout's year</div></div>
      <div class="fact"><div class="fact__num">18</div><div class="fact__label">Scouts earned free summer camp</div></div>
      <div class="fact"><div class="fact__num">5</div><div class="fact__label">families made the Winner's Circle</div></div>
    </div>
    <div class="pu__goal">
      <h3>Thank you, Pack 3049</h3>
      <p>Every hour on a doorstep, at a booth or behind the table paid for a year of Scouting. The sale and the settle up are
         now closed. Questions about your family's account? Ask the Popcorn Kernel through your den leader or the
         <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a>. The rest of this page explains how the sale works, and it
         will be updated before the 2027 season starts.</p>
    </div>
  </div>
</section>

<!-- POPCORN SALE UPDATE. Replace the numbers each week. Hides itself after data-until. -->
<section class="section pu" id="update" data-until="2026-12-07">
  <style>
    .pu .pu__head { display:flex; flex-wrap:wrap; align-items:baseline; justify-content:space-between; gap:.4rem 1.2rem; margin-bottom:1.2rem; }
    .pu .pu__asof { font-family:var(--mono); font-size:.72rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--ink-soft); }
    .pu .fact__num { font-size:2.1rem; }
    .pu .pu__goal { margin-top:1.8rem; background:var(--white); color:var(--ink); border:2.5px solid var(--pine-800); border-radius:var(--radius); box-shadow:0 5px 0 var(--pine-800); padding:1.2rem 1.3rem; }
    .pu .pu__goal h3 { margin:0 0 .3rem; }
    .pu .pu__goal p { margin:.2rem 0 0; }
    .pu .calc__bar { margin-top:1rem; }
    .pu .pu__cols { display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:1.2rem; margin-top:1.8rem; }
  </style>
  <div class="wrap">
    <div class="pu__head">
      <div>
        <span class="eyebrow">The 2026 sale is over</span>
        <h2 style="margin:0">How we finished</h2>
      </div>
      <span class="pu__asof">Final &middot; sale ended Monday, November 23</span>
    </div>

    <div class="facts">
      <div class="fact"><div class="fact__num">$61,327</div><div class="fact__label">sold, our second best year ever</div></div>
      <div class="fact"><div class="fact__num">37</div><div class="fact__label">families covered their Scout's year</div></div>
      <div class="fact"><div class="fact__num">18</div><div class="fact__label">Scouts earned free summer camp</div></div>
      <div class="fact"><div class="fact__num">5</div><div class="fact__label">families made the Winner's Circle</div></div>
    </div>

    <div class="pu__goal" style="border-color:var(--fire-500);box-shadow:0 5px 0 var(--fire-500)">
      <h3>New deadline: settle up by Monday, December 7</h3>
      <p>The council gave the pack an extension on our popcorn payment, which was due Friday, December 4. Our new deadline to settle
         up is <strong>Monday, December 7</strong>. Getting checks in as early as possible still helps, since the pack pays the council
         the full invoice. Thank you for all the hours on doorsteps, at booths and at the table. The Scouts did an amazing job.</p>
    </div>

    <div class="pu__cols">
      <div class="card">
        <h3>What your check covers</h3>
        <ul class="checklist">
          <li><strong>All the cash you collected</strong> from popcorn sales and donations.</li>
          <li><strong>Your buyout</strong>, if your Scout sold less than $525: $300 x (525 minus sales) / 525 per Scout. The <a href="#calculator">calculator</a> below runs the math.</li>
          <li><strong>Registration</strong>, if not yet paid in Square: $100 per Scout, less one $10 sibling discount per family and the leader discount.</li>
          <li>Card sales already went to the pack, so do not include those.</li>
        </ul>
      </div>
      <div class="card">
        <h3>How to turn it in</h3>
        <ul class="checklist">
          <li>One check per family, payable to <strong>"Pack 3049"</strong>, with your Scout's name on the memo line.</li>
          <li><strong>Bring it Monday, December 7</strong> to the meeting at Cedar Creek Church, or ask the Popcorn Kernel about dropping it off sooner.</li>
          <li><strong>Checks are best</strong>, since card fees cost the pack about 3%. If a check is not possible, pay by card in Square using Popcorn Settle Up.</li>
          <li>Not sure of your amount? Ask the Popcorn Kernel through your den leader or the <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a> for your family's number and a full audit.</li>
        </ul>
      </div>
    </div>
  </div>
</section>


<section class="section">
  <div class="wrap">
    <div class="grid grid--2">
      <div>
        <span class="eyebrow">Start here</span>
        <h2>Everything costs money</h2>
        <p>Badges, belt loops, pinewood derby cars, campfire wood, pack camping gear, the Blue and Gold banquet, awards, craft supplies, and the pack's share of camp. It adds up to a real annual budget, and it works out to about <strong>$222 of programming per Scout, per year</strong>, on top of what you pay to register.</p>
        <p>Pack 3049 runs one fundraiser to cover all of it. That is deliberate. No wrapping paper in October, no cookie dough in February, no candy bars in the spring. Sell popcorn once, then spend the rest of the year actually doing Scouting.</p>
        <div class="alert">
          <h3>Popcorn does not cover registration</h3>
          <p>Two separate things, and this trips people up every year.</p>
          <p><strong>Registration is $100 per Scout, per year</strong>, for the membership year that runs August through April. <strong>Every family pays it</strong>, no matter how much popcorn their Scout sells. It goes to Scouting America and the council, not to the pack.</p>
          <p><strong>Popcorn pays for everything else</strong>: about <strong>$222 per Scout</strong> of programming, plus the council and national fees your $100 does not cover. A Scout year truly costs about $376. You pay $100. Popcorn closes the gap.</p>
        </div>
        <p><strong>A Scout who hits the pack sales goal has covered their program cost for the year.</strong> Sell past it and you build camp credit.</p>
      </div>
      <div>
        <div class="card card--accent">
          <h3>The math, plainly</h3>
          <div class="rows">
            <div><span class="k">Registration</span><span class="v">$100 per Scout, per year<small>August through April. Everyone pays this, popcorn does not cover it</small></span></div>
            <div><span class="k">True cost of a year</span><span class="v">About $376 per Scout<small>$85 national, $54 council, $15 Scout Life, about $222 pack programming</small></span></div>
            <div><span class="k">Buyout</span><span class="v">$300 per Scout<small>Instead of selling. Or any mix of the two. Due at settle up</small></span></div>
            <div><span class="k">Sales goal</span><span class="v">$525 per Scout<small>Exactly one starter pack</small></span></div>
            <div><span class="k">Free camp at</span><span class="v">$1,600<small>One session at CCLT, fully paid</small></span></div>
            <div><span class="k">Winner's Circle at</span><span class="v">$3,000<small>Pick a laptop, a TV, a 3D printer, and more</small></span></div>
            <div><span class="k">Scout keeps</span><span class="v">4 percent<small>Amazon gift card on their own sales</small></span></div>
            <div><span class="k">Pack keeps</span><span class="v">Up to 38 cents of every dollar</span></div>
            <div><span class="k">Online</span><span class="v">35 percent, and no product to haul</span></div>
          </div>
          <p class="muted" style="margin-top:1rem">Commission climbs with training, growth over last year, and total volume. Every one of those is something the pack earns together.</p>
        </div>
      </div>
    </div>
  </div>
</section>







<section class="section section--pine" style="padding:2.5rem 0">
  <div class="wrap">
    <h2 style="font-size:1.45rem;margin-bottom:.35rem">From the August 31 kickoff</h2>
    <p class="muted" style="margin-bottom:1.1rem">Everything said that night, if you missed it or want to check a number.</p>
    <div class="docs">
      <a class="doc" href="docs/pack3049-kickoff-minutes-2026-08-31.pdf">
        <span class="doc__type" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>
            <path d="M8 13h8M8 17h5"/></svg>
        </span>
        <span class="doc__text"><b>Meeting minutes</b><em>PDF &middot; 2 pages</em></span>
      </a>
      <a class="doc" href="docs/pack3049-popcorn-kickoff-2026.pdf">
        <span class="doc__type" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg>
        </span>
        <span class="doc__text"><b>Popcorn slide deck</b><em>PDF &middot; 43 slides</em></span>
      </a>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">The receipts</span>
    <h2>What the pack actually spends</h2>
    <h3 style="margin-top:2.5rem">What a Scout year actually costs</h3>
    <p>Not an estimate. These are the figures presented at the August 31 kickoff, and the full
       minutes are linked at the bottom of this page.</p>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">True cost of a Cub Scout year in Pack 3049</caption>
        <thead><tr><th scope="col">What it is</th><th scope="col">Per Scout, per year</th><th scope="col">Who it goes to</th></tr></thead>
        <tbody>
          <tr><td>Scouting America national registration</td><td>$85</td><td>National. Not ours, and we cannot discount it.</td></tr>
          <tr><td>Anthony Wayne Area Council fee</td><td>$54</td><td>Local camps, training, district events, the Scout Shop</td></tr>
          <tr><td><em>Scout Life</em> magazine</td><td>$15</td><td>Mailed to your house. The pack covers it.</td></tr>
          <tr><td>Pack programming</td><td>About $222</td><td>Badges, derby, camping, craft supplies, awards, Blue and Gold</td></tr>
          <tr><td><strong>True cost of a Scout year</strong></td><td><strong>About $376</strong></td><td><strong>What it actually takes to run one Scout for a year</strong></td></tr>
          <tr><td><strong>What your family pays</strong></td><td><strong>$100</strong></td><td><strong>The pack registration fee, August through April</strong></td></tr>
          <tr><td><strong>The gap</strong></td><td><strong>About $276</strong></td><td><strong>Covered by popcorn. Every dollar of it.</strong></td></tr>
        </tbody>
      </table>
    </div>
    <p class="muted">The pack's whole annual budget is a little over $25,000. At this year's commission
       rate that takes roughly $66,000 in sales to break even, which is why the sale matters as much as
       it does.</p></section>

<section class="section section--pine">
  <div class="wrap">
    <span class="eyebrow">Proven success</span>
    <h2>Five years, first in council</h2>
    <div class="table-scroll">
      <table>
        <caption class="visually-hidden">Pack 3049 popcorn sales by year</caption>
        <thead><tr><th scope="col">Year</th><th scope="col">Total sales</th><th scope="col">Result</th></tr></thead>
        <tbody>
          <tr><td>2021</td><td>$24,524</td><td>1st in council</td></tr>
          <tr><td>2022</td><td>$49,982</td><td>1st in council</td></tr>
          <tr><td>2023</td><td>$40,000</td><td>1st in council</td></tr>
          <tr><td>2024</td><td>$45,724</td><td>1st in council</td></tr>
          <tr><td><strong>2025</strong></td><td><strong>$64,939</strong></td><td>1st in council, best year on record</td></tr>
        </tbody>
      </table>
    </div>
    <p class="muted">Every dollar of that came from Scouts who were nervous the first time they knocked on a door, and were not by the tenth.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">This season</span>
    <h2>Key dates</h2>
    <div class="grid grid--2">
      <div>
        <ul class="sched">
          <li data-date="2026-08-26"><span class="when">Week of Aug 24</span><span class="what">Popcorn arrives<span class="where">The pack's full season order is delivered. Distribution details go out in BAND.</span></span></li>
          <li data-date="2026-08-31"><span class="when">Mon Aug 31</span><span class="what">Popcorn Kick-Off at the pack meeting<span class="where">Cedar Creek Church, 6:30 PM. Order forms, Square setup, <a href="#storefronts">storefront sign ups</a>, and water rockets.</span></span></li>
          <li data-date="2026-10-23"><span class="when">Fri Oct 23</span><span class="what">Return day<span class="where">Unsold product goes back to council by noon. This is the only return window all season.</span></span></li>
          <li data-date="2026-11-25"><span class="when">Wed Nov 25</span><span class="what">Final sale day<span class="where">All money and order forms due to the popcorn kernel.</span></span></li>
        </ul>
      </div>
      <div>
        <ul class="sched">
          <li data-date="2026-12-07"><span class="when">Mon Dec 7</span><span class="what">Settle up deadline<span class="where">One check per family to Pack 3049. The council extended the payment date from Friday, December 4.</span></span></li>
          <li data-date="2026-12-07"><span class="when">Mon Dec 7</span><span class="what">Camp credit and Winner's Circle forms due</span></li>
          <li data-date="2026-12-13"><span class="when">Sun Dec 13</span><span class="what">Payouts, and Amazon gift cards to Scouts</span></li>
        </ul>
        <div class="callout">
          <p><strong>Sell early.</strong> The first few weeks are consistently the strongest weeks of the season, every single year. Scouts who start on day one almost always finish first, and they finish sooner.</p>
        </div>
        <div class="callout callout--info">
          <p><strong>Three numbers to remember:</strong> <strong>$525</strong> pays for your Scout's year, <strong>$1,600</strong> earns them free summer camp at CCLT, and <strong>$3,000</strong> gets them into the Winner's Circle Club. Everything they sell also earns 4 percent back as an Amazon gift card.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">Pick your lane</span>
    <h2>Four ways to sell</h2>
    <div class="grid grid--4">
      <div class="card card--accent">
        <h3>Show and sell</h3>
        <p>Set up in a high traffic spot with product in hand. The pack buys inventory up front, so your Scout hands a bag over the moment someone buys.</p>
      </div>
      <div class="card card--accent">
        <h3>Show and deliver</h3>
        <p>Take popcorn door to door and sell it on the spot. No waiting, no second trip, no order forms to chase down later.</p>
      </div>
      <div class="card card--accent">
        <h3>Take order</h3>
        <p>The traditional way. Go door to door with the order form, then deliver after the sale closes. Good for Scouts who would rather not haul a wagon.</p>
      </div>
      <div class="card card--accent">
        <h3>Online</h3>
        <p>Your Scout gets a personal link to send to family anywhere in the country. Ships direct from PRP, free shipping, and it still counts toward their total.</p>
      </div>
    </div>

    <div class="grid grid--2" style="margin-top:2rem">
      <div class="card">
        <h3>Storefront shifts</h3>
        <p>The pack books shifts at local stores through the council, and you sign up for the ones that fit your family.</p>
        <ul class="checklist checklist--yes">
          <li>Book up to 14 days in advance</li>
          <li>Two hour shifts</li>
          <li>Pick your location</li>
          <li>Reserve your time</li>
        </ul>
        <p class="muted">Two Scouts and two registered adults per shift, Class A uniform. Shifts fill fast, so grab them the day they open. <a href="#storefronts">Book one below.</a></p>
      </div>
      <div class="card">
        <h3>Taking cards with Square</h3>
        <p>The pack runs card sales through <strong>Square</strong>, same as last year, so nobody has to turn down a customer who is not carrying cash. In practice that is most customers.</p>
        <p>Your den leader gets you set up at the kick-off. If Square gives you trouble mid-season, tell the popcorn kernel right away rather than working around it, because every sale needs to land in the system to count toward your Scout's total.</p>
      </div>
    </div>

    <div class="booking" id="storefronts" style="margin-top:2.25rem">
      <div>
        <span class="eyebrow">Sign up</span>
        <h3>Book a storefront shift</h3>
        <p>Storefront shifts are booked through the pack's own scheduler. Pick the store, pick the time, and it is yours.</p>
        <ul class="checklist checklist--yes">
          <li>Opens 14 days ahead, so check back weekly</li>
          <li>Two hour shifts</li>
          <li>Two Scouts and two registered adults per shift</li>
          <li>Class A uniform</li>
        </ul>
        <div class="btn-row" style="margin-top:1.2rem">
          <a class="btn btn--primary" href="https://outlook.office365.com/book/CubScoutsPack3049Popcorn@indianatechedu.onmicrosoft.com/">Reserve a shift</a>
        </div>
      </div>
      <figure class="booking__qr">
        <img src="images/storefront-qr.png" width="600" height="600" alt="QR code linking to the Pack 3049 storefront shift booking page" loading="lazy">
        <figcaption>Scan to book</figcaption>
      </figure>
    </div>

    <div class="callout callout--info">
      <p><strong>Shop online at <a href="https://prpopcornstore.com">prpopcornstore.com</a>.</strong> Every purchase is credited to your Scout and the pack by name, shipping is free, there is nothing to deliver, and online orders count toward your Scout's total, camp credit, and Winner's Circle just like everything else. This is the one to send to grandparents three states away.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">The product mix</span>
    <h2>What we sell</h2>
    <p class="muted" style="max-width:66ch">Pecatonica River Popcorn, sold through the Anthony Wayne Area Council. Family owned and making popcorn since 1983. These twelve are what Pack 3049 stocks in person this season.</p>

    <ul class="products">
      <li class="product">
        <div class="product__img" style="--tin:#f4dd9a">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>2 lb Yellow Popping Corn</span></div>
          <img src="images/products/popping-corn.jpg" alt="2 lb Yellow Popping Corn" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">2 lb Yellow Popping Corn</h3>
          <p class="product__price">$15</p>
          <p class="product__allergen"><strong>Allergens:</strong> No allergens listed.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 2 tbsp (30g) &middot; 110 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>1g</dd></div>
                <div><dt>Saturated fat</dt><dd>0g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>0mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>22g</dd></div>
                <div><dt>Dietary fiber</dt><dd>5g</dd></div>
                <div><dt>Total sugars</dt><dd>0g</dd></div>
                <div><dt>Added sugars</dt><dd>0g</dd></div>
                <div><dt>Protein</dt><dd>3g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Yellow popping corn.</p>
              <p class="nut__contains"><strong>Contains:</strong> No allergens listed.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#d9973f">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Caramel Corn, TV bucket</span></div>
          <img src="images/products/caramel.jpg" alt="Caramel Corn, TV bucket" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Caramel Corn, TV bucket</h3>
          <p class="product__price">$15</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains milk and soy. Processed with peanuts and tree nuts.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 3/4 cup (30g) &middot; 120 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>4g</dd></div>
                <div><dt>Saturated fat</dt><dd>1g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>20mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>21g</dd></div>
                <div><dt>Dietary fiber</dt><dd>1g</dd></div>
                <div><dt>Total sugars</dt><dd>15g</dd></div>
                <div><dt>Added sugars</dt><dd>15g</dd></div>
                <div><dt>Protein</dt><dd>1g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Brown sugar, popcorn, corn syrup, white sugar, corn oil, water, butter (cream, salt), soy lecithin, baking soda, salt, natural flavor.</p>
              <p class="nut__contains"><strong>Contains:</strong> Milk, soy. Processed in a facility that also processes peanuts and tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#f0a63a">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Cheddar Cheese</span></div>
          <img src="images/products/cheddar.jpg" alt="Cheddar Cheese" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Cheddar Cheese</h3>
          <p class="product__price">$20</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains milk. Processed with soy, peanuts, and tree nuts.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 2 cups (28g) &middot; 170 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>14g</dd></div>
                <div><dt>Saturated fat</dt><dd>6g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>200mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>10g</dd></div>
                <div><dt>Dietary fiber</dt><dd>3g</dd></div>
                <div><dt>Total sugars</dt><dd>2g</dd></div>
                <div><dt>Added sugars</dt><dd>0g</dd></div>
                <div><dt>Protein</dt><dd>2g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Popcorn, coconut and/or vegetable oil (canola, corn, sunflower oil), cheddar cheese (cultured milk, salt, enzymes, whey, buttermilk, salt, natural flavor, disodium phosphate, lactic acid, silicon dioxide), paprika, natural flavor.</p>
              <p class="nut__contains"><strong>Contains:</strong> Milk. Processed in a facility that also processes soy, peanuts and tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#9cbf4a">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Jalapeno Cheese</span></div>
          <img src="images/products/jalapeno-cheese.jpg" alt="Jalapeno Cheese" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          <span class="product__new">New this year</span>
          <h3 class="product__name">Jalapeno Cheese</h3>
          <p class="product__price">$20</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains milk. Processed with soy, peanuts, and tree nuts.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 2 cups (28g) &middot; 170 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>13g</dd></div>
                <div><dt>Saturated fat</dt><dd>5g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>220mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>10g</dd></div>
                <div><dt>Dietary fiber</dt><dd>3g</dd></div>
                <div><dt>Total sugars</dt><dd>1g</dd></div>
                <div><dt>Added sugars</dt><dd>0g</dd></div>
                <div><dt>Protein</dt><dd>2g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Popcorn, coconut and/or vegetable oil (canola, corn, sunflower oil), cheddar cheese (cultured milk, salt, enzymes), whey, buttermilk, salt, natural flavor, disodium phosphate, lactic acid, silicon dioxide, maltodextrin, dehydrated jalapeno pepper, salt, monosodium glutamate, whey, cheddar and blue cheese blend (milk, salt, cultures, enzymes), onion powder, soybean oil, reduced lactose whey, natural flavor, citric acid, FD&amp;C Yellow #6, disodium phosphate, nonfat dry milk, FD&amp;C Yellow #5, disodium inosinate and guanylate, natural spice, extractives of turmeric and paprika, paprika, natural flavor.</p>
              <p class="nut__contains"><strong>Contains:</strong> Milk. Processed in a facility that also processes soy, peanuts and tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#b98a5e">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Trail Mix</span></div>
          <img src="images/products/trail-mix.jpg" alt="Trail Mix" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Trail Mix</h3>
          <p class="product__price">$20</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains peanuts, almonds, cashews, soy, and milk.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 1/4 cup (30g) &middot; 150 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>10g</dd></div>
                <div><dt>Saturated fat</dt><dd>2g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>75mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>12g</dd></div>
                <div><dt>Dietary fiber</dt><dd>2g</dd></div>
                <div><dt>Total sugars</dt><dd>3g</dd></div>
                <div><dt>Added sugars</dt><dd>2g</dd></div>
                <div><dt>Protein</dt><dd>5g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Peanuts, raisins, M&amp;M'S milk chocolate candies (milk chocolate [sugar, chocolate, skim milk, cocoa butter, lactose, milkfat, soy lecithin, salt, natural flavor], sugar, cornstarch, less than 1% of: corn syrup, dextrin, colors, carnauba wax, gum acacia), almonds, cashews, vegetable oil (peanut and/or soy), salt.</p>
              <p class="nut__contains"><strong>Contains:</strong> Peanuts, almonds, cashews, soy, milk. May contain Brazil nuts, filberts (hazelnuts), macadamia nuts, pecans, pistachios, walnuts. May contain an occasional pit or shell fragment.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#f7cf6b">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Buttery Microwave, 15 pack</span></div>
          <img src="images/products/butter-microwave.jpg" alt="Buttery Microwave, 15 pack" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Buttery Microwave, 15 pack</h3>
          <p class="product__price">$25</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains milk.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 1 cup popped (8g) &middot; 35 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>2g</dd></div>
                <div><dt>Saturated fat</dt><dd>1g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>75mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>4g</dd></div>
                <div><dt>Dietary fiber</dt><dd>1g</dd></div>
                <div><dt>Total sugars</dt><dd>0g</dd></div>
                <div><dt>Added sugars</dt><dd>0g</dd></div>
                <div><dt>Protein</dt><dd>1g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Popcorn, palm oil, salt, butter flavor (maltodextrin, food starch-modified, milk fat, natural flavors, tocopherols), annatto extract, natural flavor.</p>
              <p class="nut__contains"><strong>Contains:</strong> Milk.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#efe0b4">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Kettle Corn Microwave, 15 pack</span></div>
          <img src="images/products/kettle-corn.jpg" alt="Kettle Corn Microwave, 15 pack" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Kettle Corn Microwave, 15 pack</h3>
          <p class="product__price">$25</p>
          <p class="product__allergen"><strong>Allergens:</strong> No allergens listed.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 1 cup popped (8g) &middot; 35 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>2g</dd></div>
                <div><dt>Saturated fat</dt><dd>1g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>55mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>4g</dd></div>
                <div><dt>Dietary fiber</dt><dd>1g</dd></div>
                <div><dt>Total sugars</dt><dd>0g</dd></div>
                <div><dt>Added sugars</dt><dd>0g</dd></div>
                <div><dt>Protein</dt><dd>1g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Popcorn, palm oil, salt, sucralose.</p>
              <p class="nut__contains"><strong>Contains:</strong> No allergens listed.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#c8823a">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Caramel with Sea Salt</span></div>
          <img src="images/products/caramel-sea-salt.jpg" alt="Caramel with Sea Salt" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Caramel with Sea Salt</h3>
          <p class="product__price">$25</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains milk and soy. Processed with peanuts and tree nuts.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 3/4 cup (30g) &middot; 120 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>4g</dd></div>
                <div><dt>Saturated fat</dt><dd>1g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>150mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>21g</dd></div>
                <div><dt>Dietary fiber</dt><dd>1g</dd></div>
                <div><dt>Total sugars</dt><dd>15g</dd></div>
                <div><dt>Added sugars</dt><dd>15g</dd></div>
                <div><dt>Protein</dt><dd>1g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Brown sugar, popcorn, corn syrup, white sugar, corn oil, water, butter (cream, salt), sea salt, soy lecithin, baking soda, salt, natural flavor.</p>
              <p class="nut__contains"><strong>Contains:</strong> Milk, soy. Processed in a facility that also processes peanuts and tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#8fc9d4">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Sea Salt Splash</span></div>
          <img src="images/products/sea-salt-splash.jpg" alt="Sea Salt Splash" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Sea Salt Splash</h3>
          <p class="product__price">$25</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains milk, soy, peanuts, and tree nuts.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 1/2 cup (30g) &middot; 130 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>5g</dd></div>
                <div><dt>Saturated fat</dt><dd>3g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>200mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>20g</dd></div>
                <div><dt>Dietary fiber</dt><dd>1g</dd></div>
                <div><dt>Total sugars</dt><dd>15g</dd></div>
                <div><dt>Added sugars</dt><dd>15g</dd></div>
                <div><dt>Protein</dt><dd>1g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Caramel corn (brown sugar, white sugar, popcorn, corn syrup, corn oil, water, butter (cream, salt), soy lecithin, baking soda, natural flavor), milk wafers (sugar, vegetable oil (palm kernel oil and hydrogenated palm kernel oil), cocoa powder, nonfat dry milk solids, whole milk solids, whey powder, soy lecithin, salt and artificial flavor), sea salt, natural flavor, peanut oil, almond oil and cashew oil.</p>
              <p class="nut__contains"><strong>Contains:</strong> Milk, soy, peanuts and tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#a8b98a">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Mountain Munch</span></div>
          <img src="images/products/mountain-munch.jpg" alt="Mountain Munch" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          <span class="product__new">New this year</span>
          <h3 class="product__name">Mountain Munch</h3>
          <p class="product__price">$25</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains soy, peanuts, milk, and tree nuts.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 1/2 cup (28g) &middot; 120 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>5g</dd></div>
                <div><dt>Saturated fat</dt><dd>2.5g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>115mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>19g</dd></div>
                <div><dt>Dietary fiber</dt><dd>1g</dd></div>
                <div><dt>Total sugars</dt><dd>15g</dd></div>
                <div><dt>Added sugars</dt><dd>15g</dd></div>
                <div><dt>Protein</dt><dd>1g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> Caramel corn (brown sugar, white sugar, popcorn, corn syrup, corn oil, water, butter (cream, salt), sea salt, soy lecithin, baking soda, natural flavor), milk wafer (sugar, vegetable oil (palm kernel oil and hydrogenated palm kernel oil), cocoa powder, nonfat dry milk solids, whole milk solids, whey powder, soy lecithin, salt, and artificial flavor), white wafer (sugar, vegetable oil (palm kernel oil and hydrogenated palm kernel oil), whey powder, whole milk solids, nonfat dry milk solids, soy lecithin, salt, and artificial flavor), natural flavor, peanut oil, almond oil, cashew oil.</p>
              <p class="nut__contains"><strong>Contains:</strong> Soy, peanuts, milk, tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#c69a6b">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Freedom Pretzels</span></div>
          <img src="images/products/freedom-pretzels.jpg" alt="Freedom Pretzels" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Freedom Pretzels</h3>
          <p class="product__price">$30</p>
          <p class="product__allergen"><strong>Allergens:</strong> Contains soy, wheat, and milk.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">Serving size 4 pieces (28g) &middot; 140 calories</p>
              <dl class="nut__grid">
                <div><dt>Total fat</dt><dd>6g</dd></div>
                <div><dt>Saturated fat</dt><dd>3.5g</dd></div>
                <div><dt>Trans fat</dt><dd>0g</dd></div>
                <div><dt>Sodium</dt><dd>220mg</dd></div>
                <div><dt>Total carbohydrate</dt><dd>19g</dd></div>
                <div><dt>Dietary fiber</dt><dd>0g</dd></div>
                <div><dt>Total sugars</dt><dd>10g</dd></div>
                <div><dt>Added sugars</dt><dd>9g</dd></div>
                <div><dt>Protein</dt><dd>2g</dd></div>
              </dl>
              <p class="nut__ing"><strong>Ingredients:</strong> White chocolate (sugar, cocoa butter, whole milk powder, nonfat dry milk, butterfat, soy lecithin, vanilla extract), pretzels (enriched wheat flour [contains ferrous sulfate, niacin, thiamin mononitrate, riboflavin, folic acid, corn syrup, salt, vegetable oil (may contain one or more of the following: canola, corn, soybean), malt syrup, sodium bicarbonate, yeast]). Contains less than 2% of colors (spirulina extract, vegetable juice color, annatto extract), medium chain triglycerides, sunflower lecithin.</p>
              <p class="nut__contains"><strong>Contains:</strong> Soy, wheat, milk. May contain peanuts, almonds, cashews, filberts (hazelnuts), macadamia nuts, pecans, pistachios, walnuts.</p>
            </div>
          </details>
        </div>
      </li>
      <li class="product">
        <div class="product__img" style="--tin:#e8b04a">
          <div class="product__tin"><svg viewBox="0 0 48 48" fill="#0b1c14" aria-hidden="true"><path d="M24 6c4 0 6.5 3 6 6.5 3.3-1.2 6.5 1 6.5 5 0 3-2 5.2-4.3 6.2 2.2 2 3.3 4.4 3.3 7.3 0 6.4-5.6 12-11.5 12S12.5 37 12.5 30.6c0-2.9 1.1-5.3 3.3-7.3C13.5 22.3 11.5 20.1 11.5 17c0-4 3.2-6.2 6.5-5-.5-3.5 2-6 6-6z" opacity=".85"/></svg><span>Cheese Lovers collection</span></div>
          <img src="images/products/cheese-lovers.jpg" alt="Cheese Lovers collection" loading="lazy" onload="this.classList.add(&#39;is-loaded&#39;)" onerror="this.remove()">
        </div>
        <div class="product__body">
          
          <h3 class="product__name">Cheese Lovers collection</h3>
          <p class="product__price">$50</p>
          <p class="product__allergen"><strong>Allergens:</strong> A mixed collection. Contains milk; check each item's label for full allergens.</p>
          <details class="nut">
            <summary>Nutrition and ingredients</summary>
            <div class="nut__body">
              <p class="nut__serve">A mixed tin, not one flavor</p>
              <p>Check the tin for which cheeses are inside, then read those panels. Every cheese flavor
                 Pecatonica River makes is <strong>2 cups (28g) per serving, 170 calories</strong>, and
                 every one <strong>contains milk</strong>.</p>
              <dl class="nut__grid">
                <div><dt>Cheddar Cheese</dt><dd>14g fat &middot; 200mg sodium</dd></div>
                <div><dt>White Cheddar</dt><dd>14g fat &middot; 200mg sodium</dd></div>
                <div><dt>Jalapeno Cheese</dt><dd>13g fat &middot; 220mg sodium</dd></div>
              </dl>
              <p class="nut__contains"><strong>Contains:</strong> Milk. Processed in a facility that also
                 processes soy, peanuts and tree nuts.</p>
            </div>
          </details>
        </div>
      </li>
    </ul>

    <div class="callout callout--info">
      <p><strong>Tap "Nutrition and ingredients" on any product</strong> for the full panel: serving size, calories, fat, sodium, sugars, protein, the complete ingredient list, and the allergen statement. It is here because families ask, and because several Scouts in this pack have nut allergies.</p>
      <p><strong>Always read the actual package before serving.</strong> This is transcribed from Pecatonica River Popcorn as of September 2026. The pack is not the manufacturer, formulations change, and the label on the tin in your hand is the one that counts. <a href="https://pecatonicariverpopcorn.com/nutrition-information/">PRP nutrition information</a>.</p>
      <p>Full nutrition facts for every product: <a href="https://pecatonicariverpopcorn.com/nutrition-information/">pecatonicariverpopcorn.com</a></p>
    </div>

    <p class="muted">Military donations are also available for customers who want to support Scouting without taking product home. The online store carries larger gift tins and bundles that we do not stock in person.</p>

    <div class="callout">
      <p><strong>Caramel Corn and Kettle Corn go first.</strong> Every year. If your Scout is picking what to load in the wagon, start there, and expect Kettle Corn to be gone by mid season.</p>
    </div>
  </div>
</section>

<section class="section section--pine">
  <div class="wrap">
    <span class="eyebrow">What Scouts get</span>
    <h2>Rewards</h2>
    <p class="muted" style="max-width:66ch">Three milestones worth aiming at, and one thing every Scout earns no matter what they sell.</p>

    <div class="tiers" style="margin-top:1.75rem">
      <div class="tier">
        <div class="tier__amt">$525</div>
        <div class="tier__label">Sell this much</div>
        <h3>Your year is paid for</h3>
        <p>Registration and program fees, covered. Anything past this builds toward the next two.</p>
      </div>
      <div class="tier">
        <div class="tier__amt">$1,600</div>
        <div class="tier__label">Sell this much</div>
        <h3>Free summer camp at CCLT</h3>
        <p>A Cub Scout who sells <strong>$1,600</strong> earns one session of Cub Resident Camp at Camp Chief Little Turtle, free. Three days, two nights, aquatics, BB guns, archery, and the campfire.</p>
        <p class="muted">Camp credit is nontransferable, can only be used at CCLT, and Scouts may not combine their sales with a sibling's to reach it. Credit earned this season is used for the 2027 camp season.</p>
      </div>
      <div class="tier tier--top">
        <div class="tier__amt">$3,000</div>
        <div class="tier__label">Sell this much</div>
        <h3>Winner's Circle Club</h3>
        <p>Scouts who sell <strong>$3,000</strong> in popcorn join the council's Winner's Circle Club and <strong>pick one prize</strong> from the list below. Show and sell, take order, and online sales all count toward it.</p>
      </div>
    </div>

    <h3 style="margin-top:2.5rem">Winner's Circle: pick one</h3>
    <ul class="prizes">
      <li><span>Gift card</span>$200 Amazon</li>
      <li><span>Gift card</span>$200 Best Buy</li>
      <li><span>Gift card</span>$200 AMC</li>
      <li><span>Prize</span>Game table</li>
      <li><span>Prize</span>Drum set</li>
      <li><span>Prize</span>3D printer</li>
      <li><span>Prize</span>40 inch SmartCast TV</li>
      <li><span>Prize</span>Laptop</li>
    </ul>

    <div class="grid grid--2" style="margin-top:2.5rem">
      <div class="card">
        <h3>Every Scout: 4 percent back, in Amazon</h3>
        <p>This one has no minimum. Pack 3049 skips the prize catalog, takes the higher commission instead, and pays <strong>4 percent of each Scout's own sales</strong> straight back to them as an Amazon gift card at the end of the season. Sell $1,000, get $40 to spend on whatever you actually want.</p>
        <p class="muted">This is the pack's own reward and it stacks with everything above.</p>
      </div>
      <div class="card">
        <h3>Pie in the face</h3>
        <p>The pack's favorite tradition. Top sellers earn the right to put a pie in a leader's face, in front of everybody, at a pack meeting. Several leaders have learned not to volunteer.</p>
      </div>
    </div>

    <div class="callout callout--info">
      <p><strong>Crossing over to a troop?</strong> The council sets the Scouts BSA camp credit at <strong>$2,500</strong> in sales for one session of Scout Resident Camp. Worth knowing for Arrow of Light Scouts heading to a troop in the spring.</p>
    </div>

  </div>
</section>

<section class="section" id="advertising">
  <div class="wrap">
    <span class="eyebrow">The fun part</span>
    <h2>Make the stand your own</h2>
    <div class="grid grid--2" style="align-items:start;margin-top:1.25rem">
      <div>
        <p style="font-size:1.12rem">Signs, price tags, a donation jar, decorations. Let your Scout
           build the stand they want and put their name on it. A table a kid decorated themselves sells
           better than a folding table with a box on it, and they know it.</p>
        <p>We have put together printables you can use as they are, or mix in with whatever your Scout
           comes up with. Print them, cut them out, tape them up.</p>
        <p><strong>Mostly, have fun with it.</strong> A popcorn stand is a Scout practicing confidence,
           talking to strangers, being creative, and running a tiny business. The popcorn is almost the
           side project.</p>
        <div class="docs" style="margin-top:1.25rem">
          <a class="doc" href="docs/pack3049-popcorn-advertising-kit.pdf">
            <span class="doc__type" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/>
                <path d="M6 14h12v8H6z"/></svg>
            </span>
            <span class="doc__text"><b>Print the advertising kit</b><em>PDF &middot; 7 pages</em></span>
          </a>
        </div>
      </div>
      <div>
        <figure class="adkit">
          <img src="images/advertising-kit-preview.jpg" width="1342" height="420" loading="lazy" alt="Four pages from the Pack 3049 advertising kit: a popcorn sale poster listing all ten products with prices and allergens, a Donations to Pack 3049 Are Welcome poster showing what donations pay for, a Cub Scouts Pack 3049 Leo Indiana logo sheet, and a page of cut-out price tags.">
          <figcaption>What is inside</figcaption>
        </figure>
        <ul class="checklist checklist--yes">
          <li><strong>Popcorn sale poster</strong> with all ten products, prices, and allergens</li>
          <li><strong>Donations welcome poster</strong> showing what a donation actually pays for</li>
          <li><strong>Two donation jar signs</strong>, ready to cut out</li>
          <li><strong>Pack 3049 logo sheet</strong> for the front of the table</li>
          <li><strong>Cut-out price tags</strong> for every price: $15, $20, $25, and $30</li>
        </ul>
        <p class="muted">Prints on plain letter paper. Cardstock holds up better outdoors, and a sheet
           protector or packing tape keeps a sign alive through a windy Saturday.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="fair">
  <div class="wrap">
    <span class="eyebrow">The easiest place to start</span>
    <h2>Grabill Country Fair</h2>
    <div class="grid grid--2" style="align-items:start;margin-top:1.25rem">
      <div>
        <div class="bigevent__meta">
          <div><span class="k">Thursday and Friday</span><span class="v">Open all day<small>September 10 and 11, the whole time the fair is open. Gates are at 10:00 AM.</small></span></div>
          <div><span class="k">Saturday</span><span class="v">After the parade<small>September 12, from the end of the parade until the fair closes at 9:00 PM</small></span></div>
          <div><span class="k">Where</span><span class="v">The main drag<small>Directly in front of Grabill Veterinary Clinic, 13328 Main Street</small></span></div>
          <div><span class="k">Wear</span><span class="v">Class A<small>The full uniform. This one is a uniform event.</small></span></div>
        </div>
        <div class="btn-row" style="margin-top:1.25rem">
          <a class="btn btn--primary" href="https://maps.google.com/?q=Grabill+Veterinary+Clinic,+Grabill,+IN">Get directions</a>
        </div>
      </div>
      <div>
        <p><strong>No sign-up. No shift. Nothing to bring.</strong> The pack runs a booth all three days
           and keeps it stocked. Show up in Class A with a parent, take a turn at the table, and leave
           whenever you need to.</p>
        <h3>Why this one matters</h3>
        <p>If your Scout is nervous about selling, this is the place to start. Everyone walking past is
           already in a good mood, the booth does half the work, and there is always an experienced family
           standing there to show your Scout how it goes.</p>
        <p>Families have sold around <strong>$2,000 at the fair in a single weekend</strong>. It is the
           best three days of the season.</p>
        <p class="muted">Bring a chair if you plan to stay a while. Log every sale in Square so your Scout
           gets the credit.</p>
      </div>
    </div>

    <div class="host">
      <div class="host__body">
        <span class="eyebrow">Thank you to our hosts</span>
        <h3>Grabill Veterinary Clinic</h3>
        <p>Our booth sits on their lawn every year because a <strong>Pack 3049 family</strong> offered the
           space. Dr. James C. Robbins and his team have cared for animals in Grabill since 1996, small and
           large alike, dogs and cats through horses, cows, goats and sheep, with farm calls Monday through
           Friday. Say thank you when you walk past this weekend.</p>
        <div class="host__meta">
          <div><span class="k">Find them</span><span class="v">13328 Main Street<small>Grabill, IN 46741</small></span></div>
          <div><span class="k">Call</span><span class="v"><a href="tel:+12606278303">260-627-8303</a><small>Closed daily 12:30 to 1:00 PM</small></span></div>
        </div>
        <div class="btn-row" style="margin-top:1.1rem">
          <a class="btn btn--solid" href="https://grabillvetclinic.com/">Visit their website</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="square">
  <div class="wrap">
    <span class="eyebrow">Do not skip this</span>
    <h2>Every sale goes in Square</h2>
    <div class="grid grid--2" style="align-items:start;margin-top:1.25rem">
      <div>
        <p style="font-size:1.12rem"><strong>Every registered Scout gets their own Square login</strong>,
           emailed to the address on the registration form. Watch for it.</p>
        <p><strong>Every sale and every donation goes in Square. Cash included.</strong> Not just card
           payments. If it is not in Square, your Scout does not get credit for it and the pack cannot
           reconcile the season.</p>
        <p>That credit is what drives the 4 percent gift card, free camp at $1,600, and the Winner's
           Circle at $3,000. A cash sale logged on a napkin is a sale your Scout does not get paid for.</p>
      </div>
      <div>
        <div class="card card--accent">
          <h3>The short version</h3>
          <ul class="checklist checklist--yes">
            <li>Watch your email for your Scout's Square login</li>
            <li>Log <strong>every</strong> sale, cash or card</li>
            <li>Log <strong>every</strong> donation too</li>
            <li>Do it at the table, not from memory later</li>
          </ul>
          <p class="muted" style="margin-top:.75rem">Never got your login, or cannot find the email?
             Tell a Cubmaster and it gets resent.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">Coach your Scout</span>
    <h2>The script, and what actually works</h2>
    <div class="grid grid--2">
      <div>
        <div class="card card--accent">
          <h3>The script</h3>
          <p class="oath" style="font-size:1.05rem">"Hello! My name is ______ and I am with Pack 3049. I am selling popcorn to earn my way to camp and support our camp outings. I have some great popcorn flavors available. My favorite flavor is ______, and I know you will love our popcorn. Would you consider supporting me?"</p>
          <p><strong>Always thank the customer, even when they say no.</strong> Be cordial and kind. That part is not a sales technique, it is the whole point.</p>
        </div>
      </div>
      <div>
        <h3>Selling tips</h3>
        <ul class="checklist checklist--yes">
          <li><strong>Be in uniform.</strong> A clean Class A does half the work.</li>
          <li><strong>Know the products.</strong> Names, flavors, and which one is your favorite.</li>
          <li><strong>Practice the pitch.</strong> Out loud, at home, before the first door.</li>
          <li><strong>Have confidence and smile.</strong> Let your Scout do the talking, not the parent.</li>
          <li><strong>Thank every customer.</strong> Every single one.</li>
        </ul>
        <h3 style="margin-top:1.75rem">Safety</h3>
        <ul class="checklist">
          <li>Buddy system, always. Never sell alone.</li>
          <li>An adult with them at every door and every storefront.</li>
          <li>Road rules: sidewalks, crosswalks, watch for cars backing out.</li>
          <li>Money stays with the adult, not in a Scout's pocket.</li>
          <li>Be home before dark.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">If selling is not for you</span>
    <h2>Three ways to cover the program cost</h2>
    <div class="grid grid--3">
      <div class="card card--accent"><h3>Sell popcorn</h3><p>Reach the pack sales goal and your Scout's year is paid for. Order forms, storefronts, and online orders all count toward it.</p></div>
      <div class="card card--accent"><h3>Buyout</h3><p><strong>$300</strong> instead of selling, or any combination of sales and buyout, due at settle up. No guilt, no follow up, no explanation needed. The $100 registration fee is separate and still applies.</p></div>
      <div class="card card--accent"><h3>Calendar fundraiser</h3><p>An alternative for families who would rather sell something other than popcorn.</p></div>
    </div>
    <div class="callout callout--info">
      <p><strong>And if none of that is realistic right now,</strong> talk to a Cubmaster. Financial assistance exists, the conversation stays private, and no child has ever been turned away from Pack 3049 over money.</p>
    </div>
  </div>
</section>

<section class="section" id="calculator">
  <div class="wrap">
    <span class="eyebrow">Do the math yourself</span>
    <h2>Buyout calculator</h2>
    <p class="muted" style="max-width:68ch">Type in what your Scout has sold so far and see exactly where you stand. Nothing is sent anywhere. The number stays in your own browser, so you can come back and update it as the season goes.</p>

    <form class="calc" id="buyout-calc" style="margin-top:1.75rem">
      <div class="calc__field">
        <div class="calc__input">
          <label for="calc-sales">Sales so far</label>
          <span class="hint">Total dollars sold: order form, storefronts, and online all count.</span>
          <div class="calc__box">
            <span class="calc__dollar" aria-hidden="true">$</span>
            <input type="number" id="calc-sales" min="0" step="1" inputmode="decimal" placeholder="0" autocomplete="off">
          </div>
        </div>
        <button type="button" class="calc__reset" id="calc-reset">Clear</button>
      </div>

      <div class="calc__grid" aria-live="polite">
        <div class="calc__stat">
          <span class="k">Credited to the pack</span>
          <span class="v" id="calc-credit">$0</span>
          <span class="n">38 cents of every dollar your Scout sells goes to Pack 3049.</span>
        </div>
        <div class="calc__stat calc__stat--owe" id="calc-owe-box">
          <span class="k" id="calc-owe-label">Buyout still owed</span>
          <span class="v" id="calc-owe">$200</span>
          <span class="n" id="calc-owe-note">Or sell $526 more and owe nothing.</span>
        </div>
        <div class="calc__stat">
          <span class="k">Your Scout's gift card</span>
          <span class="v" id="calc-back">$0</span>
          <span class="n">4 percent of their own sales, paid in Amazon at the end of the season.</span>
        </div>
      </div>

      <div class="calc__bar" id="calc-bar"><i></i></div>
      <p class="calc__scale"><span>$0</span><span>Program covered at $525</span></p>

      <ul class="calc__next" id="calc-next">
        <li><span class="m">$525</span><span class="t">to cover the program cost</span></li>
        <li><span class="m">$1,600</span><span class="t">to free camp at CCLT</span></li>
        <li><span class="m">$3,000</span><span class="t">to the Winner's Circle Club</span></li>
      </ul>

      <p class="calc__note"><strong>How this works:</strong> the pack credits your Scout 38 cents on every dollar sold. The buyout is the pack's <em>program</em> cost per Scout, and whatever your sales have not already covered is what a buyout would be. Sell enough and it reaches zero. <strong>This does not include the $100 registration fee</strong>, which every family pays separately for the August through April membership year. This is an estimate to help you plan, not a bill. The popcorn kernel's numbers are the official ones.</p>
    </form>

  </div>
</section>

<section class="section">
  <div class="narrow center">
    <h2>Questions about the sale?</h2>
    <p>Ask either Co-Cubmaster, or post in the <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a>, where weekly sales updates go out all season.</p>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
  </div>
</section>
''',
)

# ---------------------------------------------------------------- CAMP
PAGES["camp.html"] = (
    "Summer Camp | Cub Scout Pack 3049",
    "Everything Pack 3049 families need for Cub Scout resident camp at Camp Chief Little Turtle: swim checks, departure day, the daily schedule, the packing list, campsite setup, health forms, and trading post hours.",
    """
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Pack 3049 summer camp</span>
    <h1>Camp Chief Little Turtle</h1>
    <p class="lede">Three days, two nights, and the single best thing the pack does all year. Everything you need to get your Scout there is on this page.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid grid--2">
      <div>
        <span class="eyebrow">The basics</span>
        <h2>At a glance</h2>
        <div class="rows">
          <div><span class="k">Dates</span><span class="v"><strong>Wednesday, July 22 through Friday, July 24, 2026</strong><br>Three days, two nights. Our pack attends the first three days of camp.</span></div>
          <div><span class="k">Location</span><span class="v">Camp Chief Little Turtle<br>2282 S 500 E, Pleasant Lake, IN 46779<br><a href="https://ccltbsa.org">ccltbsa.org</a></span></div>
          <div><span class="k">Meet at</span><span class="v">Cedar Creek Church, roughly 8:00 to 8:30 AM on July 22<br><span class="muted">Tentative. The final time is confirmed closer to camp.</span></span></div>
          <div><span class="k">Program</span><span class="v">Cub Scout Resident Camp</span></div>
          <div><span class="k">Our site</span><span class="v">Shawnee, the campsite Pack 3049 originally built</span></div>
        </div>
      </div>
      <div>
        <div class="card card--accent">
          <h3>2026 theme: Knights of the Turtle Kingdom</h3>
          <p>Since the passing of King Jack, the kingdom seeks brave and loyal knights to defend and rebuild the Turtle Kingdom. Scouts test their skills to become knights, and every pack is encouraged to build a Pack Shield with a Pack Crest.</p>
          <p><strong>There is an award for the best shield.</strong> Pack 3049 intends to win it.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--pine">
  <div class="wrap">
    <span class="eyebrow">Do these six things</span>
    <h2>Action items for every family</h2>
    <ol class="steps" style="margin-top:1.5rem;max-width:70ch">
      <li><strong>Optional:</strong> bring your Scout to a pre camp swim check on July 16 or July 21. Details below.</li>
      <li>Turn in your Scout's Scouting America Health Form, <strong>Parts A and B</strong>.</li>
      <li>Confirm your camp payment is complete.</li>
      <li>Adults staying at camp: complete <strong>Safeguarding Youth</strong> training.</li>
      <li>Start gathering gear from the packing list.</li>
      <li><strong>Pack a sack lunch for Day 1.</strong> Lunch is not provided on arrival day.</li>
    </ol>
    <ul class="jumpnav" style="margin-top:2.25rem">
      <li><a href="#swim">Swim check</a></li>
      <li><a href="#departure">Departure day</a></li>
      <li><a href="#schedule">Daily schedule</a></li>
      <li><a href="#packing">Packing list</a></li>
      <li><a href="#campsite">Campsite and teardown</a></li>
      <li><a href="#health">Health forms</a></li>
      <li><a href="#tradingpost">Trading post and meals</a></li>
    </ul>
  </div>
</section>

<section class="section" id="swim">
  <div class="wrap">
    <span class="eyebrow">Section 1</span>
    <h2>Before camp: the swim check</h2>
    <div class="callout callout--info">
      <p><strong>This is completely optional.</strong> If you cannot make either date, no worries at all. Swim testing can be done at camp instead. These dates just exist for your convenience.</p>
    </div>
    <div class="grid grid--2">
      <div>
        <p>Doing the swim check early saves time, because there is less waiting at camp, and it means more fun, because Scouts get straight into activities on arrival day. It is entirely your choice.</p>
        <p><strong>The swim check is for Cub Scouts and adults.</strong> Everyone who will be in the water at camp needs a swim certification, so adults attending camp should complete one too.</p>
        <h3>How check in works</h3>
        <ol class="steps">
          <li>Not a YMCA member? Go to the front desk and say you are here for the Cub Scout swim check. They will check you in.</li>
          <li>Come back to the Aquatics area.</li>
          <li>Pack leaders will be there to get your Scout checked in.</li>
          <li>The test takes 10 to 15 minutes at most, as long as there is not a long line.</li>
          <li>All paperwork is submitted to the camp coordinator and the Scout Office for you. You do not need to do anything else.</li>
          <li>Rinse off, change in the locker rooms, and head home.</li>
        </ol>
      </div>
      <div>
        <div class="card card--accent">
          <h3>Two dates to choose from</h3>
          <ul class="sched" style="margin-bottom:1rem">
            <li><span class="when">Thu Jul 16</span><span class="what">6:00 to 7:30 PM</span></li>
            <li><span class="when">Tue Jul 21</span><span class="what">6:00 to 7:30 PM</span></li>
          </ul>
          <p class="muted">Earliest arrival 6:00 PM, latest arrival 7:30 PM.</p>
          <p><strong>Jackson R. Lehman Family YMCA</strong><br>
          5680 YMCA Park Dr. W.<br>
          Fort Wayne, IN 46835</p>
          <p>Indoor pool, so rain or shine.</p>
          <p><strong>Wear and bring:</strong> come in your swimsuit. Bring a towel, flip flops, and anything else you need.</p>
          <p><a href="https://maps.google.com/?q=5680+YMCA+Park+Dr+W,+Fort+Wayne,+IN+46835">Get directions</a></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="departure">
  <div class="wrap">
    <span class="eyebrow">Section 2</span>
    <h2>Departure day, Wednesday July 22</h2>
    <p class="muted" style="max-width:70ch">This schedule is tentative and based on previous years. Exact times and final instructions go out closer to camp.</p>

    <div class="alert">
      <h3>Pack a lunch. Seriously.</h3>
      <p><strong>Lunch is NOT provided at camp on Day 1.</strong> Every Scout needs a packed sack lunch on departure day. Please double check this before you leave home. It is missed every single year.</p>
    </div>

    <div class="grid grid--2">
      <div>
        <h3>At Cedar Creek Church, about 8:00 to 8:30 AM</h3>
        <p>Everyone checks in at the church first. We verify that:</p>
        <ul class="checklist">
          <li>Health forms have been submitted</li>
          <li>Swim information is up to date</li>
          <li>Camp payments have been made</li>
        </ul>
        <p>Then we load everyone's gear into the trailer, hand out camp shirts, and carpool up to camp together.</p>
      </div>
      <div>
        <h3>Arriving at Camp Chief Little Turtle</h3>
        <ol class="steps">
          <li>Our camp coordinator checks in all medical documentation and required paperwork.</li>
          <li>Once check in is complete, everyone receives their camp wristbands.</li>
          <li>The trailer heads to our campsite while parents and Scouts hike in. <strong>Personal vehicles stay in the parking lot.</strong> Only the truck and trailer are allowed on campsite grounds.</li>
          <li>At the campsite we unload the trailer, set up tents, and get ready for a few days of adventure.</li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="section" id="schedule">
  <div class="wrap">
    <span class="eyebrow">Section 3</span>
    <h2>Daily camp schedule</h2>
    <p class="muted">Subject to change. Our pack attends Wednesday July 22 through Friday July 24.</p>
    <div class="table-scroll">
      <table class="sched-table">
        <caption class="visually-hidden">Three day camp schedule by time</caption>
        <thead>
          <tr><th scope="col">Time</th><th scope="col">Day 1, Wed Jul 22</th><th scope="col">Day 2, Thu Jul 23</th><th scope="col">Day 3, Fri Jul 24</th></tr>
        </thead>
        <tbody>
          <tr><td>6:30 AM</td><td></td><td>Reveille</td><td>Reveille</td></tr>
          <tr><td>7:15 AM</td><td></td><td>Camp breakfast</td><td>Camp breakfast</td></tr>
          <tr><td>8:00 AM</td><td><strong>Meet and check in at Cedar Creek Church</strong>, 8:00 to 8:30 AM</td><td></td><td></td></tr>
          <tr><td>8:30 AM</td><td></td><td>Assembly and flag raising</td><td>Assembly and flag raising</td></tr>
          <tr><td>8:45 AM</td><td></td><td>Leader meeting</td><td>Leader meeting</td></tr>
          <tr><td>9:00 AM</td><td>Depart for camp, carpool</td><td>Session 1</td><td>Session 1</td></tr>
          <tr><td>10:00 AM</td><td rowspan="3">Unit arrival and campsite setup.<br><span class="evt-flag">Lunch is NOT provided.</span></td><td>Session 2</td><td>Session 2</td></tr>
          <tr><td>11:00 AM</td><td>Session 3</td><td>Session 3</td></tr>
          <tr><td>12:00 PM</td><td>Lunch</td><td>Lunch</td></tr>
          <tr><td>1:00 PM</td><td></td><td>Rest time</td><td>Rest time</td></tr>
          <tr><td>2:00 PM</td><td rowspan="2">Camp orientation. Staff guides meet units in the campsites.</td><td>Session 4</td><td>Session 4</td></tr>
          <tr><td>3:00 PM</td><td>Session 5</td><td>Session 5</td></tr>
          <tr><td>4:00 PM</td><td></td><td>Session 6</td><td>Session 6</td></tr>
          <tr><td>4:30 PM</td><td>Leader meeting</td><td></td><td></td></tr>
          <tr><td>5:30 PM</td><td>Camp dinner</td><td>Camp dinner</td><td>Camp dinner</td></tr>
          <tr><td>6:45 PM</td><td>Assembly and flag lowering</td><td>Assembly and flag lowering</td><td>Assembly and flag lowering</td></tr>
          <tr><td>7:15 PM</td><td><strong>Opening campfire</strong></td><td>Open program, 7:15 to 9:00 PM</td><td><strong>Closing campfire</strong></td></tr>
          <tr><td>10:00 PM</td><td>Taps, lights out</td><td>Taps, lights out</td><td>Taps, lights out</td></tr>
        </tbody>
      </table>
    </div>
    <p class="muted">Sessions run about 50 minutes. Dens move through the rotation together, and the specific rotation is assigned at camp.</p>

    <h3 style="margin-top:2.5rem">What the sessions are</h3>
    <div class="grid grid--3">
      <div class="card card--stem"><h3>Aquatics</h3><p>Water adventures at the waterfront. This is why the swim check matters.</p></div>
      <div class="card card--stem"><h3>RATA</h3><p>BB guns, slingshots, and archery at the ranges. Usually the runaway favorite.</p></div>
      <div class="card card--stem"><h3>Crafts</h3><p>Finding your way and art projects, indoors at the lodges when the sun is brutal.</p></div>
      <div class="card card--stem"><h3>Adventure</h3><p>Games, skits, and knife safety. Bears and older earn toward the Whittlin' Chip.</p></div>
      <div class="card card--stem"><h3>Flex</h3><p>Unit led time. Fishing, hiking, games, or whatever our pack decides to do with it.</p></div>
      <div class="card card--stem"><h3>Open program</h3><p>Thursday evening, 7:15 to 9:00 PM. Camp wide activities, families welcome.</p></div>
    </div>

    <h3 style="margin-top:2.5rem">Uniform guide</h3>
    <div class="grid grid--2">
      <div class="card">
        <h3>Class A</h3>
        <p>Official Scout uniform, neckerchief, slide, and optional hat.</p>
        <p><strong>Required for:</strong> dinner every day, the opening campfire on the first day, and the closing campfire on the last day.</p>
      </div>
      <div class="card">
        <h3>Class B</h3>
        <p>The pack T shirt we hand out on departure day, or another T shirt.</p>
        <p><strong>Worn:</strong> all other times during camp.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="packing">
  <div class="wrap">
    <span class="eyebrow">Section 4</span>
    <h2>Packing checklist</h2>
    <div class="callout">
      <p><strong>Bring no more than you need for two nights and three days.</strong> Mark every item with your Scout's <strong>name</strong> and <strong>Pack 3049</strong>. Pack in a duffel bag or backpack. Light is right.</p>
    </div>
    <div class="grid grid--4" style="align-items:start">
      <div class="card">
        <p class="checklist__head">Clothing</p>
        <ul class="checklist">
          <li>Pajamas or other sleepwear</li>
          <li>Class A Scout shirt and neckerchief</li>
          <li>Pack 3049 Class B shirts, daily if possible</li>
          <li>Light jacket or sweatshirt</li>
          <li>Shorts (3)</li>
          <li>Pants (1)</li>
          <li>Underclothes (3)</li>
          <li>Camp hat</li>
          <li>Swimsuit and beach towel, wear on the first day</li>
          <li>Shoes, 2 pairs: tennis shoes and hiking shoes if you have them</li>
          <li>Rain poncho</li>
        </ul>
      </div>
      <div class="card">
        <p class="checklist__head">Toiletries and personal</p>
        <ul class="checklist">
          <li>Bath towel and wash cloth</li>
          <li>Toothbrush and toothpaste</li>
          <li>Soap and shampoo</li>
          <li>Comb</li>
        </ul>
        <p class="checklist__head" style="margin-top:1.4rem">Optional</p>
        <ul class="checklist">
          <li>Shower shoes</li>
          <li>Small carrying bag</li>
          <li>Camera</li>
          <li>Sunglasses</li>
          <li>Extra shirts</li>
          <li>Stamps and envelopes</li>
          <li>Religious materials</li>
          <li>Watch</li>
          <li>Folding pocket knife, Whittlin' Chip required</li>
          <li>Wallet and spending money</li>
          <li>Fishing equipment</li>
          <li>Personal first aid kit</li>
          <li>Cub Scout handbook</li>
        </ul>
      </div>
      <div class="card">
        <p class="checklist__head">Equipment and supplies</p>
        <ul class="checklist">
          <li>Sleeping bag and pad</li>
          <li>Pillow</li>
          <li><strong>Water bottle</strong></li>
          <li>Flashlight or head lamp, plus extra batteries</li>
          <li>Sunscreen, SPF 30 or higher</li>
          <li>Dirty clothes bag</li>
          <li>Camp chair</li>
          <li>Mosquito repellent</li>
          <li>Whittlin' Chip, for Bears, Webelos, and AOL</li>
        </ul>
        <p class="muted" style="margin-top:1rem">Coolers and drinks are fine to bring to the campsite.</p>
      </div>
      <div class="card">
        <p class="checklist__head">Do not bring</p>
        <ul class="checklist checklist--warn">
          <li>Food in tents</li>
          <li>Open toed shoes, sandals, or flip flops</li>
          <li>Electronics of any kind: music players, tablets, games, phones</li>
          <li>Bicycles</li>
          <li>Sheath or fixed blade knives</li>
          <li>Alcohol, cigarettes, or drugs</li>
          <li>Fireworks, flammables, or anything else dangerous</li>
        </ul>
      </div>
    </div>
    <div class="callout callout--info">
      <p><strong>No gear? Not a problem.</strong> The pack has tents and extra tarps to lend. Just ask a leader well before departure day, and do not go buy a camping setup for a first campout.</p>
    </div>
  </div>
</section>

<section class="section" id="campsite">
  <div class="wrap">
    <span class="eyebrow">Section 5</span>
    <h2>Campsite setup and Friday teardown</h2>
    <div class="callout">
      <p><strong>Our home at CCLT is the Shawnee campsite.</strong> Pack 3049 always camps at Shawnee. We are the pack that originally created that campsite, so we have a lot of legacy there. It is a large wooded site with a pavilion, four patrol sites, and it sits right by the shower house.</p>
    </div>
    <div class="grid grid--2">
      <div>
        <h3>Setting up on arrival, Wednesday</h3>
        <ol class="steps">
          <li>At the church in the morning, all campsite items are loaded into the trailer.</li>
          <li>Once we arrive at camp, all vehicles are left in the parking lot. Personal vehicles are not allowed to drive back to the campsite. Only the pack truck and trailer are permitted on campsite grounds.</li>
          <li>Everyone waits by the trailer while our coordinator turns in documentation to the camp staff.</li>
          <li>After check in and wristbands, the truck and trailer drive to the campsite while the pack, adults and Scouts together, hikes back.</li>
          <li>At the campsite we unload the trailer and everyone sets up. Each family sets up their own campsite and brings their own camping supplies.</li>
        </ol>
      </div>
      <div>
        <h3>Showers</h3>
        <p>The camp shower house is right by the Shawnee campsite. <strong>An adult from our pack must be present whenever our Scouts are using the shower facility.</strong> The camp issues one shower key per unit, and it stays with an adult leader for the whole of camp.</p>
        <p>Shower shoes are a good idea. They are on the packing list.</p>

        <h3 style="margin-top:2rem">Tearing down on Friday</h3>
        <p>Each family tears down their own tent and cleans their own site. Leave No Trace. <strong>Our campsite has to pass inspection before leaders are allowed to leave</strong>, so pack up sooner rather than later. You have two options:</p>
        <div class="card" style="margin-top:1rem">
          <h3>Option 1: preload your car</h3>
          <p>Tear down during free time and carry your supplies back to your vehicle. After the closing campfire, families usually take pictures with their Scouts and friends, and if your car is already loaded you can leave right after.</p>
        </div>
        <div class="card" style="margin-top:1rem">
          <h3>Option 2: send it back in the trailer</h3>
          <p>If you would rather not walk your gear to the car or tear down early, tear down after the closing campfire and load into the trailer, which a pack leader drives back to the church. <strong>Tell a leader if you choose this</strong>, so you get a call or text when the trailer reaches the church for pickup.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--pine" id="health">
  <div class="wrap">
    <span class="eyebrow">Section 6</span>
    <h2>Health forms, medications, and adult training</h2>
    <div class="grid grid--3">
      <div class="card">
        <h3>What has to be on file</h3>
        <ul class="checklist">
          <li>Scouting America Health Form, Parts A and B</li>
          <li>Dietary restrictions</li>
          <li>All medications, prescription and over the counter</li>
          <li>Any special dietary food items</li>
        </ul>
      </div>
      <div class="card">
        <h3>How medications work</h3>
        <p>Medications are turned in to our camp coordinator during check in at camp, along with all medical documentation. They are administered at the camp medical office.</p>
        <p><strong>Label every medication clearly with your Scout's name.</strong></p>
      </div>
      <div class="card">
        <h3>Required adult training</h3>
        <p>Every adult staying overnight at camp must complete <strong>Safeguarding Youth</strong> training beforehand. It is free, takes about 90 minutes, and is done online through your my.scouting.org account.</p>
        <p><a href="https://www.scouting.org/training/safeguarding-youth/">Take the training</a></p>
      </div>
    </div>
    <div class="callout">
      <p><strong>Questions about forms, medications, dietary needs, or logistics?</strong> Contact our camp coordinator through the pack. Reach out early rather than the week before, because health forms are what hold families up every year.</p>
      <p>Camp families also have their own <a href="{bandcamp}">BAND chat just for CCLT</a>. That is the fastest place to ask a packing question at 9 PM the night before departure.</p>
    </div>
  </div>
</section>

<section class="section" id="tradingpost">
  <div class="wrap">
    <span class="eyebrow">Section 7</span>
    <h2>Trading post and meal times</h2>
    <div class="grid grid--2">
      <div>
        <h3>Trading post and quartermaster hours</h3>
        <p>Scouts will want a little spending money for souvenirs and snacks. Hours during our stay:</p>
        <div class="rows">
          <div><span class="k">Day 1, Wed</span><span class="v">1:00 to 5:00 PM<br>6:15 to 7:00 PM<br>After the campfire until 9:00 PM</span></div>
          <div><span class="k">Day 2, Thu</span><span class="v">8:00 to 9:15 AM<br>12:30 to 2:00 PM<br>6:30 to 8:00 PM</span></div>
          <div><span class="k">Day 3, Fri</span><span class="v">8:00 to 9:15 AM<br>12:30 to 2:00 PM<br>6:30 to 8:00 PM<br>After the campfire until 9:00 PM</span></div>
        </div>
      </div>
      <div>
        <h3>Meals at the dining hall</h3>
        <p>Arrive at the dining hall <strong>with your whole unit five minutes before your scheduled meal time</strong> to wash hands and line up. A staff member directs you into the meal line once the entire unit is accounted for.</p>
        <p>Our pack's specific meal rotation times are shared at camp.</p>
        <h3 style="margin-top:2rem">About the campsites</h3>
        <p>There are twelve campsites at Camp Chief Little Turtle. Each one has several patrol sites, a pit latrine, wash stand, fire ring, picnic table, and plenty of firewood. Mosquito nets are available to check out through the camp quartermaster.</p>
        <p>The full campsite map and descriptions are on the camp's own site at <a href="https://ccltbsa.org">ccltbsa.org</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">The rest of the year</span>
    <h2>Camping closer to home</h2>
    <div class="grid grid--3">
      <div class="card"><h3>Pack camp-in</h3><p>An indoor overnight at the church in the fall. Games, a movie, way too much pizza, and a sleeping bag on a gym floor. A great first overnight for Lions and Tigers.</p></div>
      <div class="card"><h3>Hikes</h3><p>Fall hikes at Metea County Park and other Allen County parks. Easy distances, real trails, and usually a scavenger hunt.</p></div>
      <div class="card"><h3>Spring campout</h3><p>A weekend at a local council camp once the weather turns. Tents, campfire cooking, and outdoor skills toward rank adventures.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="narrow center">
    <h2>Prepared. For fun. Ready for adventure.</h2>
    <p>Questions about camp, forms, medications, or gear? Call or email either Co-Cubmaster, any time.</p>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
    <div class="btn-row">
      <a class="btn btn--primary" href="{bandcamp}">Join the camp BAND chat</a>
      <a class="btn btn--solid" href="{band}">The main pack BAND group</a>
    </div>
    <p class="muted" style="margin-top:1.25rem;max-width:64ch">Two different groups, on purpose. The <strong>camp chat</strong> is just for families going to CCLT: packing questions, carpools, and anything that comes up during the week itself. The <strong>pack group</strong> is where everything else lives all year.</p>
  </div>
</section>
""".replace("{band}", BAND).replace("{bandcamp}", BAND_CAMP),
)

# ---------------------------------------------------------------- GALLERY
PAGES["gallery.html"] = (
    "Photo Gallery | Cub Scout Pack 3049",
    "Photos from Pack 3049: pack meetings, the Pinewood Derby, summer camp, hikes, and service projects.",
    """
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Gallery</span>
    <h1>Proof it's this much fun</h1>
    <p class="lede">Derby day, muddy hikes, pies to the face, and a lot of proud kids holding badges.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">

    <p class="lede" style="max-width:68ch">Our photo albums live in the places pack families already check every week. Here is what
       you will find in them, and where to look.</p>

    <div class="grid grid--2" style="margin-top:2rem">
      <div class="card card--accent">
        <h3>Pinewood Derby</h3>
        <p>Build night at the church, where a block of pine and four nails turn into something
           that moves. Then race day: cars on the track, the whole pack leaning over the rail,
           and a winners' circle where every Scout gets something.</p>
      </div>
      <div class="card card--accent">
        <h3>Summer camp</h3>
        <p>A week at Camp Chief Little Turtle. Archery and BB range, swimming, the Shawnee
           campsite, and a closing campfire that most kids talk about until the next one.</p>
      </div>
      <div class="card card--accent">
        <h3>Pack meetings and awards</h3>
        <p>Rank advancement, the fall carnival, and yes, pie in the face night. This is where
           badges get handed out in front of everybody, which is the whole point.</p>
      </div>
      <div class="card card--accent">
        <h3>Outdoors and service</h3>
        <p>Fall hikes at Metea Park, marching in the Grabill Days parade, and the service
           projects our Scouts do for the community that chartered us.</p>
      </div>
    </div>

    <div class="cta-row" style="margin-top:2.25rem">
      <a class="btn btn--primary" href="{facebook}">See the photos on Facebook</a>
      <a class="btn btn--solid" href="{band}">Photos and updates on BAND</a>
    </div>
    <p class="muted" style="margin-top:1rem;max-width:64ch">The Facebook group is private to pack
       families, so ask to join and a leader will let you in.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="narrow">
    <h2>Photo policy</h2>
    <p>We post photos of pack activities to show families what Scouting looks like. We do not publish Scouts' full names, ages, schools, or any contact information alongside photos. If you would rather your child not appear on this site or in pack social media, tell any leader and we will honor it, no explanation needed.</p>
    <p>Most of what we post day to day goes in the <a href="{facebook}">pack Facebook group</a>, which is private to pack families. To opt your child out, contact either Co-Cubmaster.</p>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
  </div>
</section>
""".replace("{facebook}", FACEBOOK).replace("{band}", BAND),
)

# ---------------------------------------------------------------- FAQ
PAGES["faq.html"] = (
    'Parent Questions | Cub Scout Pack 3049',
    'Answers to the questions new Cub Scout families ask most: cost, time commitment, uniforms, girls in Scouting, popcorn, and what happens after 5th grade.',
    r'''
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Questions and answers</span>
    <h1>Everything parents ask</h1>
    <p class="lede">The honest answers, including the ones about time and money.</p>
  </div>
</section>

<section class="section">
  <div class="narrow">

    <h2>Getting started</h2>

    <details class="faq"><summary>What exactly is Cub Scouting?</summary><div class="faq__body">
      <p>Cub Scouting is the kindergarten through 5th grade program of Scouting America. Kids meet in small groups by grade, work through age appropriate adventures in a handbook, earn ranks, and get outdoors. The whole thing is built to be done with a parent alongside, not instead of one.</p>
    </div></details>

    <details class="faq"><summary>Can girls join?</summary><div class="faq__body">
      <p>Yes. Pack 3049 is a family pack and girls and boys are both full members, in the same dens, earning the same ranks.</p>
    </div></details>

    <details class="faq"><summary>My child is shy, or has never camped, or knows nobody in the pack.</summary><div class="faq__body">
      <p>That describes about half the pack on the first night. Dens are small, leaders are parents, and kids sort themselves out fast. Come try a meeting before you decide anything.</p>
    </div></details>

    <details class="faq"><summary>Can we join in the middle of the year?</summary><div class="faq__body">
      <p>Yes, any time. Registration is prorated by Scouting America, and your Scout's den leader will help catch up on adventures. Plenty of our best Scouts started in January.</p>
    </div></details>

    <h2 style="margin-top:2.5rem">Time and commitment</h2>

    <details class="faq"><summary>How much time does this take?</summary><div class="faq__body">
      <p>A den meeting is about an hour, two or three Mondays a month. Add a monthly pack meeting and a handful of bigger events across the year: a hike, the derby, the camp-in, Blue and Gold, and summer camp if you want it. Families take what they can and skip what they cannot.</p>
    </div></details>

    <details class="faq"><summary>Do parents have to stay?</summary><div class="faq__body">
      <p>For Lions, yes. Every kindergarten Scout has an adult partner at every meeting. For older dens a parent does not have to be in the room every week, but Cub Scouting works best when you are around, and Scouting America requires at least two registered adult leaders at every activity.</p>
    </div></details>

    <details class="faq"><summary>Do I have to be a leader?</summary><div class="faq__body">
      <p>No. But the pack only runs because parents step up, and there is a job at every size: den leader, treasurer, derby crew, popcorn help, or just driving to a hike. Ask what needs doing and we will find something that fits your life.</p>
    </div></details>

    <h2 style="margin-top:2.5rem">Money</h2>

    <details class="faq"><summary>What does it cost?</summary><div class="faq__body">
      <p><strong>$100 per Scout, per year</strong> to register with Pack 3049, for the membership year that runs August through April, with discounts for families with more than one Scout and for registered adult leaders. That is under $3 a week. Most of it goes straight back out to Scouting America and the council, so the pack actually runs registration at a loss. Awards, badges, activities, and the banquet are all paid for by the popcorn sale. <strong>Popcorn does not cover the $100 registration</strong>, every family pays that. Full breakdown on the <a href="join.html">join page</a>.</p>
    </div></details>

    <details class="faq"><summary>Do we have to sell popcorn?</summary><div class="faq__body">
      <p>No. Popcorn is how most families cover the pack's program cost without writing a check, and a Scout who reaches the pack goal has that part covered. <strong>The $100 registration fee is separate and every family pays it regardless.</strong> A Scout who sells $1,600 also earns free summer camp at CCLT, and every Scout gets 4 percent of their own sales back as an Amazon gift card. Families who would rather not sell can take the buyout or do the calendar fundraiser instead. See the <a href="popcorn.html">popcorn page</a>.</p>
    </div></details>

    <details class="faq"><summary>How do we pay the $100?</summary><div class="faq__body">
      <p>At a meeting, by <strong>Venmo, card, or a check made out to Pack 3049</strong>. We do not take cash,
         only so that every payment leaves a record and nobody has to rely on memory about who paid what.</p>
      <p>Nothing is collected online when you register. You fill out the form, you get a PDF copy for your
         records that you do not need to do anything with, the Committee Chair files it with the council and
         pays the national and council fees, and you bring the $100 to a Monday meeting. That is the whole
         process.</p>
    </div></details>

    <details class="faq"><summary>What if we cannot afford it?</summary><div class="faq__body">
      <p>Then we help, quietly. Financial assistance exists at both the pack and council level and no child has ever been turned away from Pack 3049 over money. Talk to a leader.</p>
    </div></details>

    <h2 style="margin-top:2.5rem">Uniforms and gear</h2>

    <details class="faq"><summary>What do we have to buy?</summary><div class="faq__body">
      <p>The Class A uniform shirt, the neckerchief and slide for your Scout's rank, and the handbook. That is it to start. Pants, hats, and belts are optional. Ask before you buy: the pack usually has used shirts and neckerchiefs to hand down.</p>
    </div></details>

    <details class="faq"><summary>Where do we buy it?</summary><div class="faq__body">
      <p>The Anthony Wayne Scout Shop, 8315 W. Jefferson Boulevard in Fort Wayne, <a href="tel:+12604329593">(260) 432-9593</a>. Monday to Friday 8:30 AM to 5:00 PM and Saturday 9:00 AM to 1:00 PM. Bring your Scout so the shirt gets fitted, and tell them you are with Pack 3049 in the Pokagon District so the patches are right.</p>
    </div></details>

    <details class="faq"><summary>Do we need camping gear right away?</summary><div class="faq__body">
      <p>No. Nothing before summer camp, and even then the pack has tents and tarps to lend. Do not go buy a setup for a first campout.</p>
    </div></details>

    <h2 style="margin-top:2.5rem">How the pack works</h2>

    <details class="faq"><summary>What is the difference between a den meeting and a pack meeting?</summary><div class="faq__body">
      <p>A den is your Scout's grade level group, usually six to twelve kids, and that is where the actual work of Scouting happens. A pack meeting is every den plus every family together once a month for awards, skits, and a theme. Louder, shorter, more fun.</p>
    </div></details>

    <details class="faq"><summary>What is a committee meeting, and can I come?</summary><div class="faq__body">
      <p>Yes, come. The committee meeting is the pack's leadership meeting, Thursdays at 7:00 PM at Cedar Creek Church, and it is <strong>open to every parent in the pack, always</strong>. You do not need a role, an invitation, or a reason.</p>
      <p>It is where the calendar gets built, where the money gets discussed, and where decisions about camp, popcorn and events actually get made. Parents who come once usually find it is the fastest way to understand how the pack works, and showing up carries no expectation that you are taking a job. Dates are on the <a href="calendar.html">calendar</a>.</p>
    </div></details>

    <details class="faq"><summary>How do I find out about schedule changes?</summary><div class="faq__body">
      <p>The <a href="https://band.us/n/a8a0b4Jfwc2b5">BAND app</a> first, then the <a href="https://www.facebook.com/groups/784285322261671">pack Facebook group</a>. Den leaders post reminders in BAND, and that is where a snow cancellation will show up.</p>
    </div></details>

    <details class="faq"><summary>How does Scouting keep kids safe?</summary><div class="faq__body">
      <p>Every registered adult completes Youth Protection Training and passes a background check, and it is renewed regularly. Two registered adults are required at every activity, one on one contact between an adult and a Scout is prohibited, and adults staying overnight complete additional Safeguarding Youth training. If something ever concerns you, tell a leader immediately.</p>
    </div></details>

    <details class="faq"><summary>What happens after 5th grade?</summary><div class="faq__body">
      <p>Arrow of Light Scouts cross over into a Scouts BSA troop, which is the program for 11 to 17 year olds. It is a bigger, more independent version of everything they have been doing. We work with local troops and help every family find the right fit before crossover.</p>
    </div></details>

    <div class="callout callout--info" style="margin-top:2.5rem">
      <p><strong>Did not find your question?</strong> Ask a Cubmaster. Nobody has ever been the first person to ask.</p>
    </div>
    <div class="contacts">
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Nicole Howard</div>
        <a href="tel:+12605572243">(260) 557-2243</a>
        <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a>
      </div>
      <div class="contacts__card">
        <span class="contacts__role">Co-Cubmaster</span>
        <div class="contacts__name">Dan Noll</div>
        <a href="tel:+12606025134">(260) 602-5134</a>
        <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a>
      </div>
    </div>
  </div>
</section>
''',
)

# ---------------------------------------------------------------- CONTACT
PAGES["contact.html"] = (
    'Contact | Cub Scout Pack 3049',
    'Get in touch with Cub Scout Pack 3049 in Leo, Indiana. Leadership, meeting location, Facebook group, BAND app, and the Anthony Wayne Scout Shop.',
    r'''
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Contact</span>
    <h1>Come find us</h1>
    <p class="lede">Email us, catch us on a Monday night, or join the group where the pack actually talks.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="bigevent" id="home-church" style="margin-bottom:2.25rem">
      <span class="eyebrow">Where we meet</span>
      <h2>Cedar Creek Church</h2>
      <div class="grid grid--2" style="align-items:start">
        <div>
          <p style="font-size:1.15rem"><strong>Mondays at 6:30 PM during the school year.</strong>
             Walk in, ask for a Cub Scout leader, and someone will find you. First night is free and
             there is nothing to bring.</p>
          <p><strong><a href="https://cedarcreekchurch.com">Cedar Creek Church</a></strong><br>
             12606 Leo Road<br>Fort Wayne, IN 46845</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="https://maps.google.com/?q=12606+Leo+Rd,+Fort+Wayne,+IN+46845">Get directions</a>
            <a class="btn btn--solid" href="https://cedarcreekchurch.com">Visit their site</a>
          </div>
        </div>
        <div>
          <p>Cedar Creek Church hosts Pack 3049. They give us the room every Monday night, the space to
             run pack meetings, build derby cars, and hold the Blue and Gold banquet, and they have done
             it without asking for anything back.</p>
          <p>A pack does not run without somewhere to meet. <strong>They are the reason we have one.</strong></p>
          <p class="muted">Cedar Creek is our meeting home. Our chartered organization is a separate
             thing, and that is <a href="#charter">American Legion Post 409</a>, further down this page.</p>
        </div>
      </div>
    </div>

    <span class="eyebrow">Start here</span>
    <h2>Talk to a Cubmaster</h2>
    <p class="muted" style="max-width:64ch">Either one can answer anything. Call, text, or email whichever
       you reach first, and they will pull in whoever else is needed.</p>
    <div class="grid grid--2" style="margin-top:1.5rem">
      <div class="card card--accent">
        <h3>Nicole Howard</h3>
        <p class="muted" style="margin-top:-.5rem"><strong>Co-Cubmaster</strong></p>
        <p><a class="btn btn--primary" href="tel:+12605572243">(260) 557-2243</a></p>
        <p><a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a></p>
        <p class="muted">Call, text, or email. Tell us your Scout's grade and we will connect you with the right den leader.</p>
      </div>
      <div class="card card--accent">
        <h3>Dan Noll</h3>
        <p class="muted" style="margin-top:-.5rem"><strong>Co-Cubmaster</strong></p>
        <p><a class="btn btn--primary" href="tel:+12606025134">(260) 602-5134</a></p>
        <p><a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a></p>
        <p class="muted">Questions about joining, dens, camp, popcorn, money, or anything else. Start here.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="dens">
  <div class="wrap">
    <span class="eyebrow">The dens</span>
    <h2>Who your Scout meets on a Monday</h2>
    <p class="muted" style="max-width:66ch">Cub Scouts is run by grade. Your Scout joins the den that matches
       the grade they are in this year and moves up with the same group of kids every August. Each den has a
       den leader and an assistant den leader.</p>
    <div class="dens">
      <div class="den" style="--den:#ffc93c">
        <span class="den__grade">Kindergarten</span>
        <h3>Lions</h3>
        <p>Their first year. Everything is done shoulder to shoulder with a grown-up, so a parent stays for the meeting.</p>
<p class="den__lead"><strong>Den leader position is open.</strong> Until it is filled, the Cubmasters run this den. If your Scout is a Lion, this is the job that would help most.</p>
      </div>
      <div class="den" style="--den:#ff6b35">
        <span class="den__grade">1st grade</span>
        <h3>Tigers</h3>
        <p>Still with an adult partner, but starting to run at things on their own. First campout, first derby car.</p>
<p class="den__lead">Den leader and assistant den leader. You will meet both on your Scout's first night.</p>
      </div>
      <div class="den" style="--den:#3f8f5f">
        <span class="den__grade">2nd grade</span>
        <h3>Wolves</h3>
        <p>The year it clicks. Knots, hikes, and the first badges they earn without a grown-up hovering.</p>
<p class="den__lead">Den leader and assistant den leader. You will meet both on your Scout's first night.</p>
      </div>
      <div class="den" style="--den:#8a5a2b">
        <span class="den__grade">3rd grade</span>
        <h3>Bears</h3>
        <p>Tools, fires, and bigger adventures. This is where Scouts start teaching the younger dens.</p>
<p class="den__lead">Den leader and assistant den leader. You will meet both on your Scout's first night.</p>
      </div>
      <div class="den" style="--den:#00808c">
        <span class="den__grade">4th grade</span>
        <h3>Webelos</h3>
        <p>Getting ready for Scouts BSA. More responsibility, more say in what the den does.</p>
<p class="den__lead">Den leader and assistant den leader. You will meet both on your Scout's first night.</p>
      </div>
      <div class="den" style="--den:#123021">
        <span class="den__grade">5th grade</span>
        <h3>Arrow of Light</h3>
        <p>The last Cub year and the highest Cub rank. They cross over to a troop in the spring.</p>
<p class="den__lead">Den leader and assistant den leader. You will meet both on your Scout's first night.</p>
      </div>
    </div>
    <p class="muted" style="margin-top:1.5rem">Den leaders are parents. Every one of them started out
       knowing nothing about Scouting, and the training is free and mostly online.
       <a href="register.html#adult">Volunteering starts here</a>.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <h2>Stay connected</h2>
    <div class="link-tiles">
      <a class="link-tile" href="https://www.facebook.com/groups/784285322261671">
        <strong>Facebook group</strong>
        <span>Cub Scout Pack 3049. Photos, announcements, and event reminders for pack families.</span>
      </a>
      <a class="link-tile" href="https://band.us/n/a8a0b4Jfwc2b5">
        <strong>BAND app, pack group</strong>
        <span>"Cub Scouts Pack 3049" on BAND. Where den leaders post weekly reminders, sign up sheets, and last minute changes. Open the invite on your phone or desktop to join.</span>
      </a>
      <a class="link-tile" href="https://cedarcreekchurch.com">
        <strong>Cedar Creek Church</strong>
        <span>Our home church and meeting place, 12606 Leo Road. Service times, directions, and what else happens there.</span>
      </a>
      <a class="link-tile" href="https://maps.google.com/?q=14133+Leo+Rd,+Leo,+IN+46765">
        <strong>American Legion Post 409</strong>
        <span>Jack Brinker Post, 14133 Leo Road. Our chartered organization, and the reason this pack exists.</span>
      </a>
      <a class="link-tile" href="https://www.awac.org/">
        <strong>Anthony Wayne Area Council</strong>
        <span>Our local council. District events, camp registration, training, and council calendars.</span>
      </a>
      <a class="link-tile" href="https://www.scouting.org/">
        <strong>Scouting America</strong>
        <span>National program information, adult training, and the Annual Health and Medical Record.</span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid grid--2">
      <div>
        <h2>Pack leadership</h2>
        <p class="muted">Start with either Co-Cubmaster. They will point you to the right person.</p>
        <ul class="leader-list">
          <li><span class="role">Committee Chair</span><span class="name">Michael Bechill</span><br>
            <span class="muted">Leads the pack committee, recruits qualified volunteers, and handles administration.</span></li>
          <li><span class="role">Co-Cubmaster</span><span class="name">Nicole Howard</span><br>
            <a href="tel:+12605572243">(260) 557-2243</a> &middot; <a href="mailto:howardfamily411@gmail.com">howardfamily411@gmail.com</a><br>
            <span class="muted">Emcees the monthly pack meetings, supports den leaders, and coordinates the overall program.</span></li>
          <li><span class="role">Co-Cubmaster</span><span class="name">Dan Noll</span><br>
            <a href="tel:+12606025134">(260) 602-5134</a> &middot; <a href="mailto:steelers6615@gmail.com">steelers6615@gmail.com</a><br>
            <span class="muted">Emcees the monthly pack meetings, supports den leaders, and coordinates the overall program.</span></li>
          <li><span class="role">Assistant Cubmaster</span><span class="name">Nick Schall</span><br>
            <span class="muted">Helps the Cubmaster run meetings and events, and stands in when needed.</span></li>
          <li><span class="role">Treasurer</span><span class="name">Kirk Smith</span><br>
            <span class="muted">Manages the pack budget, accounts, and finances.</span></li>
          <li><span class="role">Secretary</span><span class="name">Dan Noll</span><br>
            <span class="muted">Takes meeting notes and handles pack correspondence.</span></li>
          <li><span class="role">Popcorn Kernel</span><span class="name">Michael Bechill</span><br>
            <span class="muted">Coordinates the annual product sale and money-earning projects.
            Assistant Kernel: Tammy Swanson. Both roles turn over after the 2026 season, see below.</span></li>
          <li><span class="role">Camp Coordinator</span><span class="name">Seth Hughes</span><br>
            <span class="muted">Runs summer camp: sign-ups, forms, packing lists, and the week itself.</span></li>
          <li><span class="role">Assistant Camp Coordinator</span><span class="name">Open</span><br>
            <span class="muted">Help plan and run summer camp alongside Seth. A good first volunteer job, and you go to camp anyway.</span></li>
          <li><span class="role">Den Leaders and Assistants</span><span class="name">One pair per den</span><br>
            <span class="muted">The den leader runs regular meetings for one grade and guides Scouts through their
            handbook adventures. The assistant helps manage the den and supervise activities. Tigers, Wolves,
            Bears, Webelos, and Arrow of Light are covered; the Lion den leader position is currently open.
            See <a href="#dens">the dens</a> above.</span></li>
          <li><span class="role">We are looking for help with</span><span class="name">Lion Den Leader, Assistant Camp Coordinator, Pack Trainer, Assistant Treasurer, Advancement Coordinator</span><br>
            <span class="muted">If any of those sound like you, tell a Cubmaster, or start the <a href="register.html#adult">adult application</a>. Most of these take less time than you would think.</span></li>
        </ul>
        <div class="alert" style="margin-top:1.5rem">
          <h3>Wanted: the next Popcorn Kernel, and an assistant</h3>
          <p>Popcorn pays for everything this pack does, and after the 2026 season both the Kernel and the
             Assistant Kernel roles open up for <strong>2027 and 2028</strong>.</p>
          <p><strong>The ask is that you start now, not next August.</strong> Shadow this year's sale, see how
             the order gets built, how the trailer gets unloaded, how storefronts get booked and how the money
             comes in. Then run it next year already knowing what you are doing, instead of learning it cold
             in the middle of a season.</p>
          <p>Two people, so nobody carries it alone. If you have ever thought you might want a bigger role in
             this pack, this is the one that matters most. Talk to Michael Bechill or either Co-Cubmaster.</p>
        </div>
        <p class="muted" style="margin-top:1rem">Interested in helping? The pack always has open positions, and most of them take less time than you would think.</p>
      </div>
      <div>
        <h2 id="charter">Our chartered organization</h2>
        <p class="muted">Different from our meeting place. <a href="#home-church">Cedar Creek Church</a> hosts us; Post 409 charters us.</p>
        <div class="card card--accent">
          <h3>Jack Brinker American Legion Post 409</h3>
          <p>14133 Leo Road<br>Leo, IN 46765</p>
          <p><a href="tel:+12606272628">(260) 627-2628</a></p>
          <p>Every Scouting unit is owned by a chartered organization that provides its charter, its leadership approval, and a home in the community. Pack 3049 is chartered by Post 409, and the Legion has stood behind this pack and the young people of Leo for decades.</p>
          <p class="muted">If you are a veteran looking for a way to serve again, they would like to meet you.</p>
          <p><a href="https://maps.google.com/?q=14133+Leo+Rd,+Leo,+IN+46765">Get directions</a></p>
        </div>
      </div>

      <div>
        <h2>Anthony Wayne Scout Shop</h2>
        <div class="card">
          <p>Uniforms, handbooks, patches, neckerchiefs, and gear. Same building as the council service center.</p>
          <p><strong>8315 W. Jefferson Boulevard</strong><br>Fort Wayne, IN 46804</p>
          <p><a href="tel:+12604329593">(260) 432-9593</a></p>
          <p><strong>Hours</strong><br>
          Monday to Friday, 8:30 AM to 5:00 PM<br>
          Saturday, 9:00 AM to 1:00 PM</p>
          <p class="muted">Call ahead for rank specific items or hard to find sizes. Ask about Pack 3049 in the Pokagon District so your unit numerals and district patch are right.</p>
          <p><a href="https://maps.google.com/?q=8315+W+Jefferson+Blvd,+Fort+Wayne,+IN+46804">Get directions</a></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="eyebrow">Who does what</span>
    <h2>Every job in the pack, explained</h2>
    <p class="muted" style="max-width:68ch">A pack runs entirely on parent volunteers, and most families have
       no idea what these titles actually mean. Here is the plain version. If any of them sounds like something
       you could do, that is how most of us started.</p>

    <h3 style="margin-top:2rem">Leading the program</h3>
    <p class="muted">The people in front of the Scouts.</p>
    <div class="role-defs">
        <div class="role-def"><h4>Cubmaster</h4><p>Emcees the monthly pack meetings, supports den leaders, and coordinates the overall program.</p></div>
        <div class="role-def"><h4>Assistant Cubmaster</h4><p>Helps the Cubmaster run meetings and events, and stands in when needed.</p></div>
        <div class="role-def"><h4>Den Leader</h4><p>Leads regular meetings for one grade-level den and guides Scouts through their handbook adventures.</p></div>
        <div class="role-def"><h4>Assistant Den Leader</h4><p>Helps the den leader manage the den and supervise activities.</p></div>
        <div class="role-def"><h4>Committee Chair</h4><p>Leads the pack committee, recruits qualified volunteers, and handles administration. The monthly committee meeting is open to every parent in the pack, not just people with a title.</p></div>
        <div class="role-def"><h4>Chartered Organization Representative</h4><p>The direct liaison between the pack and our sponsoring organization, American Legion Post 409. Approves every registered adult leader.</p></div>
    </div>

    <h3 style="margin-top:2.25rem">Running the pack</h3>
    <p class="muted">The committee. Mostly behind the scenes, mostly a few hours a month.</p>
    <div class="role-defs">
        <div class="role-def"><h4>Treasurer</h4><p>Manages the pack budget, accounts, and finances.</p></div>
        <div class="role-def"><h4>Secretary</h4><p>Takes meeting notes and handles pack correspondence.</p></div>
        <div class="role-def"><h4>Advancement Chair</h4><p>Tracks Scout achievements and organizes badge and rank awards.</p></div>
        <div class="role-def"><h4>Popcorn Kernel</h4><p>Coordinates the annual product sale and money-earning projects.</p></div>
        <div class="role-def"><h4>Camp Coordinator</h4><p>Runs summer camp: sign-ups, forms, packing lists, and the week itself.</p></div>
        <div class="role-def"><h4>Special Event Coordinators</h4><p>Run a single annual tradition, like the Pinewood Derby or the Blue and Gold banquet. One event, once a year, then you are done.</p></div>
    </div>

    <p style="margin-top:1.75rem"><strong>Every one of these is a parent who said yes once.</strong>
       Training is free, mostly online, and nobody expects you to know anything on day one.
       <a href="register.html#adult">Start the adult application</a> or just tell a Cubmaster you are interested.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="narrow center">
    <h2>Thinking about joining?</h2>
    <p>Start on the <a href="join.html">join page</a>, then come see us on a Monday.</p>
    <p><a class="btn btn--primary" href="register.html">Register a Scout</a></p>
  </div>
</section>
''',
)

# ---------------------------------------------------------------- REGISTER
PAGES["register.html"] = (
    "Register | Cub Scout Pack 3049",
    "Register a Scout with Cub Scout Pack 3049 in Leo, Indiana. The official Scouting America youth application, filled out on your phone in about five minutes.",
    """
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">Registration</span>
    <h1>Sign your Scout up</h1>
    <p class="lede">One form, about five minutes, and nothing due today. Then just come to a Monday meeting and bring the $100.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <section class="reg" id="register">
      <span class="reg__tag">Registration is open</span>
      <h2>Join Pack 3049 in about five minutes</h2>
      <p class="reg__lede">Answer the questions in plain language on your phone. We fill out the
         official Scouting America youth application for you, then email the completed, signed PDF
         to you and to <a href="mailto:cubpack3049@gmail.com">cubpack3049@gmail.com</a>. No printing,
         no form numbers, no paperwork to hand back at a meeting.</p>
      <div class="reg__grid">
        <ol class="reg__steps">
          <li><b>Have two things handy</b>
              <span>Your Scout's date of birth and the school and grade they are in this year.</span></li>
          <li><b>Answer the questions</b>
              <span>Plain language, no form numbers. Sign at the end with your finger.</span></li>
          <li><b>Come to a Monday meeting</b>
              <span>You will get the finished application by email as a PDF. You do not need to do
              anything with it, it is your copy. Just show up Monday at 6:30 and bring the $100.</span></li>
        </ol>
        <div class="reg__cta">
          <a class="reg__btn" href="__YOUTH_APPLICATION_URL__">Start the application</a>
          <p class="reg__note">Takes about five minutes. Nothing is due today.</p>
          <a class="reg__alt" id="adult" href="__ADULT_APPLICATION_URL__">Volunteering too? Adult application</a>
        </div>
      </div>
      <p class="reg__fine">No payment is collected online. You pay the pack $100 for the year at a
         meeting, by Venmo, card, or a check made out to <strong>Pack 3049</strong>. We do not take
         cash, only so every payment leaves a record. The pack handles the national and council fees
         from there. Cost should never keep a kid out, so if $100 is hard right now, say so to a
         Cubmaster on the <a href="contact.html">contact page</a> and it stays between you and them.</p>
    </section>

  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow">While you are here</span>
    <h2>What happens next</h2>
    <div class="grid grid--3">
      <div class="card card--accent">
        <h3>You get an email</h3>
        <p>The completed application arrives as a PDF. <strong>You do not need to do anything with it.</strong>
        It is your copy, for your records. Nothing to print, nothing to sign, nothing to hand in.</p>
      </div>
      <div class="card card--accent">
        <h3>We file it for you</h3>
        <p>The same PDF goes to the Committee Chair, who submits it to the Anthony Wayne Area Council
        and pays the national and council fees on your Scout's behalf. That part is handled.</p>
      </div>
      <div class="card card--accent">
        <h3>Adults register separately</h3>
        <p>Any parent who will be a den leader, drive to camp, or stay overnight fills out their own <a href="#adult">adult application</a>. It runs the same way and takes about as long.</p>
        <p class="muted">We do not ask for your Social Security number online. Council needs one for the background check, so a leader asks you for it in person when the form is submitted.</p>
      </div>
      <div class="card card--accent">
        <h3>You pay the pack $100</h3>
        <p>At a meeting, by <strong>Venmo, card, or a check made out to Pack 3049</strong>. No cash, so
        that every payment is tracked. That is the only money you owe, and it covers the membership year
        from August through April.</p>
      </div>
    </div>
    <div class="callout callout--info">
      <p style="margin-top:1.75rem"><strong>Then you just show up.</strong> Mondays at 6:30 PM at Cedar
         Creek Church. Come in regular clothes. We will sort out the uniform once your Scout has decided
         they like it here, and a leader will point you to the right den on your first night.</p>
      <p><strong>Not ready to sign up yet?</strong> That is completely fine. Read <a href="join.html">what it costs and what a year looks like</a>, check the <a href="calendar.html">calendar</a>, or just come to a Monday meeting and watch. Nobody will pressure you.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="narrow center">
    <h2>Questions before you sign up?</h2>
    <p>Call or email either Co-Cubmaster. They would rather answer a question now than have you wonder.</p>
    <CONTACTS_HERE>
  </div>
</section>
""".replace("<CONTACTS_HERE>", CONTACTS),
)

# ---------------------------------------------------------------- KAYAKS
# The kayak gift to Camp Chief Little Turtle.
# UPDATE THESE AS GIFTS COME IN, then run:  python3 build.py
# Only combined totals go on the site. Never a single gift, never a donor's name
# (the one exception is the sponsor card for Earth Adventures Unlimited below).
KAYAK_TOTAL = 2399.98       # what both kayaks cost, the bar's finish line
KAYAK_RAISED = 1839.98      # combined donations received so far
KAYAK_REMAINING = 560.00    # still needed (KAYAK_TOTAL minus KAYAK_RAISED)
# TODO: paste the Square donation link between the quotes when it is ready.
# This is the Square Payment Link (Donation type) for outside donors. When set, the page shows a
# "Give online with Square" button and a QR code. Left empty, outside donors are sent to the pledge form.
DONATE_URL = ""   # one "any amount" Square link, if one is ever made (not used while DONATE_LINKS is set)
# Square Payment Links for outside donors, one per amount (created Dec 14, 2026, item "2026 Kayak Gift",
# no tax). Each link can be reused by any number of donors.
DONATE_LINKS = [
    (5,   "https://square.link/u/K2eZv3IL"),
    (10,  "https://square.link/u/os989Yir"),
    (25,  "https://square.link/u/D9dC8B8Q"),
    (50,  "https://square.link/u/MZ6pWJoO"),
    (100, "https://square.link/u/ilxEglWK"),
    (250, "https://square.link/u/8kuUiaDh"),
]
# TODO: the name of the kayak donation item in Square, exactly as families will see it
# (for example "Kayak Gift"). Left empty, the page just says "the kayak donation item".
KAYAK_SQUARE_ITEM = "2026 Kayak Gift"
# TODO: paste the Apps Script web app URL (ends in /exec) for the pledge form.
# Pledges are emailed to the pack inbox. Left empty, the form shows but cannot be sent.
PLEDGE_FORM_URL = ""

assert round(KAYAK_RAISED + KAYAK_REMAINING, 2) == round(KAYAK_TOTAL, 2), (
    "Kayak numbers do not add up: KAYAK_RAISED + KAYAK_REMAINING must equal KAYAK_TOTAL")


def _usd(x):
    return "${:,.2f}".format(x)


_KAYAK_PCT = max(0, min(100, round(100 * KAYAK_RAISED / KAYAK_TOTAL)))

def _qr_svg(url):
    """Inline SVG QR code for the donation link, made at build time. If the qrcode
    library is missing, the page simply shows the button without a QR code."""
    try:
        import io
        import qrcode
        import qrcode.image.svg
    except ImportError:
        return ''
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2)
    buf = io.BytesIO()
    img.save(buf)
    svg = buf.getvalue().decode("utf-8")
    svg = svg[svg.index("<svg"):]
    svg = svg.replace("<svg ", '<svg role="img" aria-label="QR code for the online kayak gift link" ', 1)
    return svg


# The card for friends, family, businesses and anyone without a pack Square login.
if DONATE_LINKS:
    _amts = "\n".join('            <a class="amt" href="%s">$%d</a>' % (u, a) for a, u in DONATE_LINKS)
    _OUTSIDE_GIVE = (
        '<div class="give-online" id="give-online">\n'
        '          <h3>Friends, family and supporters: give online</h3>\n'
        '          <p>No Square account needed. Tap an amount, then pay with any card, Apple Pay or Google Pay.</p>\n'
        '          <div class="amt-row">\n' + _amts + '\n          </div>\n'
        '          <p class="muted">Want to give a different amount? Combine a few, <a href="#pledge">leave a pledge</a>, '
        'or make a check out to <strong>Pack 3049</strong>.</p>\n'
        '        </div>')
    _HOW_ONLINE = '<option>Online with a card</option>\n              '
elif DONATE_URL:
    _OUTSIDE_GIVE = (
        '<div class="give-online">\n'
        '          <h3>Friends, family and supporters: give online</h3>\n'
        '          <p>No Square account needed. Pay with any card, Apple Pay or Google Pay, for any amount you choose.</p>\n'
        '          <div class="give-online__row">\n'
        '            <a class="btn btn--primary" href="%s">Give online with Square</a>\n'
        '            <figure class="give-online__qr">%s<figcaption>Or scan with your phone camera</figcaption></figure>\n'
        '          </div>\n'
        '        </div>' % (DONATE_URL, _qr_svg(DONATE_URL)))
    _HOW_ONLINE = '<option>Online with a card</option>\n              '
else:
    # No public link yet: no "Coming soon" button. Outside donors are pointed to the
    # pledge form and to giving by check instead.
    _OUTSIDE_GIVE = (
        '<div>\n'
        '          <h3>Friends, family and supporters</h3>\n'
        '          <p>Not part of the pack but want to help? <a href="#pledge">Leave a pledge</a> and a leader will '
        'follow up with an easy way to give, or make a check out to <strong>Pack 3049</strong> and hand it to any '
        'pack leader.</p>\n'
        '        </div>')
    _HOW_ONLINE = ''


_SQUARE_ITEM_TEXT = ('the <strong>%s</strong> item' % KAYAK_SQUARE_ITEM) if KAYAK_SQUARE_ITEM else 'the kayak donation item'

# The pledge form posts to the Apps Script, which emails the pack inbox. Until
# PLEDGE_FORM_URL is set, the form is shown but switched off.
if PLEDGE_FORM_URL:
    _PLEDGE_OPEN, _PLEDGE_ACTION = '', PLEDGE_FORM_URL
    _PLEDGE_SUBMIT = '<button class="btn btn--primary" type="submit">Send my pledge</button>'
else:
    _PLEDGE_OPEN, _PLEDGE_ACTION = ' disabled', '#'
    _PLEDGE_SUBMIT = ('<span class="btn btn--soon" aria-disabled="true">Send my pledge'
                      '<small>Pledge form opens soon</small></span>')

# Two tandem kayaks on the water, drawn in the site palette.
KAYAK_ART = """<svg class="kayak-art" viewBox="0 0 520 300" role="img" aria-labelledby="kayak-art-t">
  <title id="kayak-art-t">Two tandem kayaks named Serenity and Firefly, side by side on calm water</title>
  <rect x="0" y="0" width="520" height="300" rx="22" fill="#eafafb"/>
  <circle cx="420" cy="70" r="34" fill="#ffc93c"/>
  <path d="M0 150 L70 92 L120 128 L190 70 L262 138 L320 104 L392 150 L460 112 L520 146 L520 172 L0 172 Z" fill="#1a4530"/>
  <path d="M0 160 L52 122 L96 150 L150 112 L214 160 L280 128 L338 160 L410 132 L470 160 L520 150 L520 180 L0 180 Z" fill="#123021"/>
  <rect x="0" y="172" width="520" height="128" fill="#b6ecf0"/>
  <g stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity=".75">
    <line x1="40" y1="276" x2="96" y2="276"/><line x1="402" y1="282" x2="470" y2="282"/>
    <line x1="236" y1="288" x2="290" y2="288"/>
  </g>
  <g>
    <path d="M40 210 C120 192 330 192 430 206 C350 228 130 230 40 210 Z" fill="#ff6b35"/>
    <path d="M60 210 C150 198 320 198 410 207" fill="none" stroke="#b83c07" stroke-width="2"/>
    <ellipse cx="170" cy="207" rx="26" ry="7" fill="#123021"/>
    <ellipse cx="300" cy="207" rx="26" ry="7" fill="#123021"/>
    <text x="235" y="223" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="600" font-size="15" fill="#123021">SERENITY</text>
  </g>
  <g>
    <path d="M90 252 C170 234 380 234 480 248 C400 270 180 272 90 252 Z" fill="#ffc93c"/>
    <path d="M110 252 C200 240 370 240 460 249" fill="none" stroke="#d9a308" stroke-width="2"/>
    <ellipse cx="220" cy="249" rx="26" ry="7" fill="#123021"/>
    <ellipse cx="350" cy="249" rx="26" ry="7" fill="#123021"/>
    <text x="285" y="265" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="600" font-size="15" fill="#123021">FIREFLY</text>
  </g>
</svg>"""

PAGES["kayaks.html"] = (
    "Kayak Gift to Camp Chief Little Turtle | Cub Scout Pack 3049",
    "Cub Scout Pack 3049 is giving two tandem kayaks, Serenity and Firefly, to Camp Chief Little Turtle for the waterfront program. Help us finish the gift.",
    """
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">A gift to Camp Chief Little Turtle</span>
    <h1>Two kayaks for the CCLT waterfront</h1>
    <p class="lede">Pack 3049 is giving two Old Town Twin Heron tandem kayaks to Camp Chief Little Turtle for the
       waterfront program, so the Scouts who come after ours can enjoy the water for years to come.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid grid--2" style="align-items:center">
      <div>
        <span class="eyebrow">The gift</span>
        <h2>Meet Serenity and Firefly</h2>
        <p>Camp Chief Little Turtle is where our Scouts spend the best three days of the year, and the waterfront is
           one of the places they talk about long after camp ends. This year the pack is giving something back:
           two tandem kayaks that will stay at CCLT for the waterfront program, ready for every Scout who paddles
           out after ours.</p>
        <p>Each Twin Heron seats two, so a Scout and a buddy, or a Scout and a parent, can share a boat. The names
           <strong>Serenity</strong> and <strong>Firefly</strong> were sponsored by a generous donor.</p>
        <div class="bigevent__meta">
          <div data-until="2026-12-14"><span class="k">See them</span><span class="v">Monday, December 14, 6:30 PM<small>On display at our Crossover and Awards Ceremony</small></span></div>
          <div data-from="2026-12-15"><span class="k">Shown</span><span class="v">Monday, December 14<small>On display at our Crossover and Awards Ceremony</small></span></div>
          <div><span class="k">Where</span><span class="v">Cedar Creek Church<small>12606 Leo Road, Fort Wayne, IN 46845</small></span></div>
          <div><span class="k">Then</span><span class="v">Delivered to Camp Chief Little Turtle<small>For the CCLT waterfront program</small></span></div>
        </div>
      </div>
      <div>
        __KAYAK_ART__
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="progress">
  <div class="wrap">
    <span class="eyebrow">Where the gift stands</span>
    <h2>__KAYAK_PCT__ percent of the way there</h2>
    <p class="lede" style="max-width:68ch">Generous donors have already given most of what the two kayaks cost.
       Here is where the combined total stands today.</p>
    <div class="facts" style="margin-top:1.6rem">
      <div class="fact"><div class="fact__num">__KAYAK_RAISED__</div><div class="fact__label">raised so far, all gifts combined</div></div>
      <div class="fact"><div class="fact__num">__KAYAK_REMAINING__</div><div class="fact__label">still needed to finish the gift</div></div>
      <div class="fact"><div class="fact__num">__KAYAK_TOTAL__</div><div class="fact__label">for both kayaks</div></div>
    </div>
    <div class="calc__bar kayak-bar" role="img" aria-label="__KAYAK_RAISED__ raised of __KAYAK_TOTAL__"><i style="width:__KAYAK_PCT__%"></i></div>
    <div class="calc__scale"><span>$0</span><span>__KAYAK_RAISED__ raised</span><span>__KAYAK_TOTAL__</span></div>
  </div>
</section>

<section class="section" id="give">
  <div class="wrap">
    <div class="bigevent">
      <span class="eyebrow">Ways to give</span>
      <h2>Help us finish the gift</h2>
      <p class="lede" style="max-width:68ch">__KAYAK_REMAINING__ stands between our Scouts and two finished kayaks
         for Camp Chief Little Turtle. Any amount helps, and every gift is counted toward the combined total above.</p>
      <div class="give-ways">
        <div>
          <h3>Current Pack 3049 families: give in Square</h3>
          <p>Use the same Square login your Scout had for the popcorn sale. It takes about a minute:</p>
          <ol class="steps">
            <li>Open the Square app and sign in with your Scout's popcorn login.</li>
            <li>Tap the <strong>Kayak Gift</strong> category, then __SQUARE_ITEM_TEXT__. You can also search for "Kayak".</li>
            <li>Type in any amount you choose.</li>
            <li>Charge your own card, or ring it as cash or check if you hand that to a leader.</li>
          </ol>
          <p class="muted">Every gift rung this way is counted toward the combined total above. It does not count
             toward popcorn sales.</p>
        </div>
        __OUTSIDE_GIVE__
        <div data-until="2026-12-14">
          <h3>In person on December 14</h3>
          <p>Give at the <strong>Crossover and Awards Ceremony on Monday, December 14 at 6:30 PM at Cedar Creek
             Church</strong>, where the kayaks will be on display.</p>
        </div>
      </div>
      <p class="muted" style="margin-bottom:0">Gifts are never listed by name or amount on this site. Questions about
         giving? Reach any of the leaders on the <a href="contact.html">contact page</a>.</p>
    </div>
  </div>
</section>

<section class="section section--tint" id="pledge">
  <div class="wrap">
    <div class="grid grid--2" style="align-items:start">
      <div>
        <span class="eyebrow">Pledge now, give later</span>
        <h2>Make a pledge</h2>
        <p>Not ready to give today, or would rather talk it over first? Leave a pledge and a Pack 3049 leader will
           follow up with you about how and when to give.</p>
        <p class="muted">Your pledge goes only to the pack inbox so a leader can follow up. It is never posted on this
           site, and we will not use it for anything else.</p>
      </div>
      <form class="pledge" method="post" action="__PLEDGE_ACTION__" accept-charset="UTF-8">
        <fieldset__PLEDGE_OPEN__>
          <legend class="visually-hidden">Kayak gift pledge</legend>
          <div class="pledge__row">
            <label for="pl-name">Your name</label>
            <input id="pl-name" name="name" type="text" autocomplete="name" maxlength="120" required>
          </div>
          <div class="pledge__row">
            <label for="pl-email">Email</label>
            <input id="pl-email" name="email" type="email" autocomplete="email" maxlength="200" required>
          </div>
          <div class="pledge__row">
            <label for="pl-phone">Phone <span class="pledge__opt">optional</span></label>
            <input id="pl-phone" name="phone" type="tel" autocomplete="tel" maxlength="40">
          </div>
          <div class="pledge__row">
            <label for="pl-amount">Pledge amount <span class="pledge__opt">optional</span></label>
            <div class="pledge__money"><span aria-hidden="true">$</span><input id="pl-amount" name="amount" type="number" min="1" step="any" inputmode="decimal"></div>
          </div>
          <div class="pledge__row">
            <label for="pl-how">How you plan to give <span class="pledge__opt">optional</span></label>
            <select id="pl-how" name="how">
              <option value="">Choose one</option>
              <option>Square, under my popcorn login</option>
              __HOW_ONLINE__<option>A check to Pack 3049</option>
              <option>In person on December 14</option>
              <option>Not sure yet, please contact me</option>
            </select>
          </div>
          <div class="pledge__row">
            <label for="pl-message">Anything else <span class="pledge__opt">optional</span></label>
            <textarea id="pl-message" name="message" rows="3" maxlength="1000"></textarea>
          </div>
          <div class="pledge__trap" aria-hidden="true">
            <label for="pl-website">Leave this empty</label>
            <input id="pl-website" name="website" type="text" tabindex="-1" autocomplete="off">
          </div>
          <div class="btn-row" style="margin-top:1rem">
            __PLEDGE_SUBMIT__
          </div>
        </fieldset>
      </form>
    </div>
  </div>
</section>

<section class="section section--tint" id="sponsor">
  <div class="wrap">
    <span class="eyebrow">With gratitude</span>
    <h2>Thank you to our sponsor</h2>
    <a class="sponsor" href="https://www.earthadventures.com">
      <span class="sponsor__logo"><img src="images/sponsors/earth-adventures-logo.png" alt="Earth Adventures Unlimited logo" loading="lazy" onload="this.classList.add('is-loaded')" onerror="this.remove()"></span>
      <span class="sponsor__text">
        <b>Earth Adventures Unlimited</b>
        <span class="sponsor__addr">1804 W. Main St., Fort Wayne, Indiana</span>
        <span class="sponsor__thanks">Thank you for your generous support of Scouting America, of Pack 3049, and of this
          gift to Camp Chief Little Turtle. Our Scouts, and the Scouts who paddle these kayaks for years to come,
          are grateful.</span>
        <span class="sponsor__link">Visit earthadventures.com</span>
      </span>
    </a>
  </div>
</section>
""".replace("__KAYAK_ART__", KAYAK_ART).replace("__OUTSIDE_GIVE__", _OUTSIDE_GIVE).replace("__HOW_ONLINE__", _HOW_ONLINE)
     .replace("__SQUARE_ITEM_TEXT__", _SQUARE_ITEM_TEXT).replace("__PLEDGE_ACTION__", _PLEDGE_ACTION)
     .replace("__PLEDGE_OPEN__", _PLEDGE_OPEN).replace("__PLEDGE_SUBMIT__", _PLEDGE_SUBMIT),
)

# Fill the kayak art and numbers into every page that shows them (this page and the home page block).
for _name, (_t, _d, _b) in list(PAGES.items()):
    PAGES[_name] = (_t, _d, _b.replace("__KAYAK_ART__", KAYAK_ART)
                                 .replace("__KAYAK_RAISED__", _usd(KAYAK_RAISED))
                                 .replace("__KAYAK_REMAINING__", _usd(KAYAK_REMAINING))
                                 .replace("__KAYAK_TOTAL__", _usd(KAYAK_TOTAL))
                                 .replace("__KAYAK_PCT__", str(_KAYAK_PCT)))

# ---------------------------------------------------------------- 404
PAGES["404.html"] = (
    "Page not found | Cub Scout Pack 3049",
    "That page could not be found.",
    """
<section class="hero hero--page">
  <div class="wrap">
    <span class="eyebrow">404</span>
    <h1>This trail dead ends</h1>
    <p class="lede">The page you were looking for is not here. Try one of these instead.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="index.html">Back to the home page</a>
      <a class="btn btn--ghost" href="register.html">Register a Scout</a>
      <a class="btn btn--ghost" href="contact.html">Contact a leader</a>
    </div>
  </div>
</section>
""",
)
