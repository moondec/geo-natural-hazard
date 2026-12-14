"""Homework assignment descriptions (assign.intro) for AGeoHazard – writes mcontent/s<n>-assign-<cmid>.intro.html.

Every description has the same blocks: lead, "What to submit" (task callout), the template – a one-page note
for M2 and M5, the common report chapters for M3, M4, M6 and M7, both with the milestone-specific items inside –,
"How it is marked" (the common 4-criterion rubric) and "Before you upload" (check callout).
Run:  python -I -X utf8 build_assign_intros.py   then  inline-iot-css.py geo.scss mcontent  and gpush.
Assignment modules themselves are created/updated by assignments.php (dates, plugins).
"""
import html, pathlib
OUT = pathlib.Path(__file__).with_name('mcontent')
W = 'http://localhost:8088'
def mod(kind, cmid): return f'{W}/mod/{kind}/view.php?id={cmid}'
def esc(s): return html.escape(s, quote=False)

# The common report skeleton. Each milestone adds its own sub-items to chapters 3–6.
CHAPTERS = [
    ('Title and metadata', 'event or area, dates, your name, the link to the saved script (test it in a private browser window)'),
    ('Aim', 'one sentence: what was mapped and why'),
    ('Data', 'collections and their IDs, acquisition dates, the AOI (area in km², how it was defined), reference data'),
    ('Method', 'the steps in the order of the script; every parameter and threshold with a one-sentence justification'),
    ('Results', 'the map(s) with legend, scale bar and source line; the numbers (tables in hectares, accuracies, counts)'),
    ('Validation and uncertainty', 'comparison with a reference and the sensitivity test where required'),
    ('Limitations and conclusions', 'clouds, phenology, resolution, speckle, sample quality – and two or three sentences on what the map can and cannot be used for'),
]

ASSIGN = {
 2: dict(cmid=392, lesson=('Google Earth Engine', 391), kind='note',
    lead='Homework after lab 2: repeat the lesson workflow (filter → median → index → classes → area table) for an index of your choice and your own area of interest. Due <strong>at the start of lab 3</strong> (the exact date and time are shown above this description and in the course calendar). You submit a link to a working Earth Engine script and a <strong>one-page note</strong> (.pdf or .docx) written to the template below.',
    submit=[
      'Create your own JavaScript code for Earth Engine that calculates the area occupied by the categories of a selected index (e.g. EVI, NDWI, SAVI, NDMI – not NDVI).',
      'Specify an area of interest (AOI) that is not very large: a city, a district or a national park (about 50–500 km²).',
      'Choose your own thresholds and justify them in one or two sentences (histogram, Inspector values, literature).',
      'Save the script, click <em>Get Link</em> and paste the link in the note and in the submission comment.',
      'Upload the note as .pdf or .docx.'],
    specific={'Data': ['the collection (<code>COPERNICUS/S2_SR_HARMONIZED</code>), the date range and the cloud filter used', 'the AOI: how you defined it (polygon, point + buffer, GAUL district)'],
              'Method': ['the index formula and its bands', 'the cloud mask you applied (SCL, Cloud Score+)', 'the thresholds and the class codes', 'the <code>scale</code> used in <code>reduceRegion</code>', 'the area per class in hectares'],
              'Results': ['the class map with a legend (the index map next to it, if both fit on the page)'],
              'Validation and uncertainty': ['three pixels checked with the Inspector (field, forest, water) and whether they fall in the expected class', 'what happens to the areas when a threshold moves by ±0.05']},
    check='The script link opens without error in a private browser window; the area table sums up to the AOI area; the thresholds in the text are the ones in the code.',
    extra=pathlib.Path(__file__).with_name('fragments').joinpath('m2_indices.html').read_text(encoding='utf-8')),   # index list with Sentinel Hub custom-script links (kept from the old description)
 3: dict(cmid=398, lesson=('Classifiers', 396),
    lead='Milestone M3 – the classification report from lab 3, due <strong>at the start of lab 4</strong> (date and time above). Submit one .pdf or .docx file with the maps, the accuracy tables and the links to both scripts from the lesson <em>Classifiers</em>, written to the template below.',
    submit=[
      'Select any area (covering 60–100 km²) with different surface types.',
      'Based on Sentinel-2 images, use a supervised (Random Forest) algorithm and make a surface classification on the basis of your own FeatureCollection (put geo-points or small polygons on the map and teach the model the surface characteristics).',
      'Based on Sentinel-2 images, determine the types of surfaces using an unsupervised algorithm (k-means). Use the same area of interest (AOI) and the same composite for both classifications.',
      'For <strong>both</strong> classifiers give the confusion matrix, the overall accuracy and kappa (for k-means after relabelling the clusters to your classes).',
      'Justify briefly the selected number of classes and in one paragraph describe your conclusions about both classifiers. Which one did the job better in your opinion and why? Use the accuracy numbers, not only the look of the map.',
      'Add the links to both scripts.'],
    specific={'Data': ['the composite: collection, date range, cloud filter and mask, bands used', 'the training data: number of sampled pixels per class, how the polygons were drawn'],
              'Method': ['Random Forest settings (number of trees, bands), the 70/30 split', 'k-means settings (k) and the cluster → class mapping you decided on', 'any improvement you tried (indices, DEM, majority filter)'],
              'Results': ['both classified maps with the same legend (0…3)', 'both confusion matrices (4 × 4), overall accuracy, producer\'s and user\'s accuracy, kappa', 'variable importance if you used <code>classifier.explain()</code>'],
              'Validation and uncertainty': ['the comparison paragraph: which classifier did better and why, with the numbers', 'optional: a visual comparison with Dynamic World (<code>GOOGLE/DYNAMICWORLD/V1</code>)']},
    check='Both script links open without error in a private browser window; both maps have a legend; the two confusion matrices are 4 × 4 and the accuracy numbers in the text match them.'),
 4: dict(cmid=431, lesson=('flood mapping', 401),
    lead='Milestone M4 – the flood extent map from lab 4, due <strong>at the start of lab 5</strong> (date and time above). Submit one .pdf or .docx report written to the template below, with the link to your copy of the UN-SPIDER flood script.',
    submit=[
      'Pick a documented flood event (Copernicus Browser highlights, EMS activation, or south-west Poland, September 2024) and define the AOI.',
      'Run the Sentinel-1 change-detection script (lesson page <em>ICEYE / the lab scripts</em>): before and after periods, polarisation, orbit pass, threshold −3 dB, speckle filter, masks.',
      'Produce the flood extent map with the event name and dates, and the flooded area in hectares.',
      'Sensitivity test: repeat with the thresholds −2 dB and −4 dB and with another filter radius (e.g. 30 m and 100 m); put the flooded areas in a table (script 4 of the lesson runs all nine combinations).',
      'Compare your map with the Global Flood Monitoring product or an EMS map of the same event – one paragraph of agreement and disagreement.',
      'Optional: the optical MNDWI map (script 1) for the same event and the two areas side by side.'],
    specific={'Data': ['<code>COPERNICUS/S1_GRD</code>: before period and after period (dates), polarisation (VH/VV), orbit pass (ascending/descending), number of scenes in each period', 'reference: GFM or EMS product used, with its date'],
              'Method': ['speckle filter radius, difference threshold (−3 dB) and what it means for the backscatter (about half of it lost)', 'the masks: permanent water (JRC GSW), slope, connected pixels'],
              'Results': ['the flood extent map (legend: flooded / permanent water), event name and dates in the title', 'the flooded area in hectares'],
              'Validation and uncertainty': ['the sensitivity table: threshold (−2 / −3 / −4 dB) × filter radius versus flooded area; the factor between the largest and the smallest area and your explanation of it', 'the comparison with GFM or EMS: where do the maps agree and disagree, and why (wind, flooded vegetation, urban areas, shadow)']},
    check='The flood layer lies along the river and not on mountain slopes; permanent lakes are not counted; the factor between the −2 dB and −4 dB areas is reported and explained; the script link opens in a private browser window.'),
 5: dict(cmid=432, lesson=('landslides', 402), kind='note',
    lead='Milestone M5 – the landslide heatmap note from lab 5, due <strong>at the start of lab 6</strong> (date and time above). A <strong>one-page note</strong> (.pdf or .docx) written to the template below, with one figure and the link to your saved script.',
    submit=[
      'Choose an event with a known date and a reference inventory: one of the cases of Handwerger et al. (2022) (Hokkaido 2018, Hiroshima 2018, Haiti 2021) or an EMS landslide activation.',
      'Run the heatmap script with your AOI, event date, pre-event window (months), post-event window (weeks); the script averages the ascending and descending ratios (if one direction has no post-event scene, use the other).',
      'Inspect the I_ratio layer on a known landslide and on an untouched slope and note the values.',
      'Vary the percentile threshold (99th, 95th, 90th), the kernel radius (1–3 km) and the length of the pre-event stack; describe how the heatmap changes.',
      'Overlay the reference (EMS grading map or a post-event Sentinel-2 true-colour image) and judge the agreement.',
      'Export the heatmap as GeoTIFF and write the note.'],
    specific={'Data': ['the Sentinel-1 orbits used (ascending, descending or their average), the pre-event and post-event windows with the number of scenes in each direction', 'the reference inventory or EMS product (name, date)'],
              'Method': ['the log-ratio formula and its sign convention (positive = darker after the event)', 'masks: slope limit, curvature, water (applied before the percentile); the percentile threshold; kernel radius and cell size', 'the I_ratio values you read on a landslide and on an untouched slope'],
              'Results': ['the heatmap with the reference overlaid, AOI outline, scale bar'],
              'Validation and uncertainty': ['which valleys agree with the reference and which do not', 'how the heatmap changed when you moved the percentile and the kernel radius']},
    appendix='SITES',
    check='The heatmap highlights the valleys that the reference shows as hit; I_ratio on untouched slopes stays near zero; flat valley floors are masked out; the GeoTIFF opens in QGIS with the right coordinates; the script link opens in a private browser window.'),
 6: dict(cmid=433, lesson=('fire detection and severity estimation', 403),
    lead='Milestone M6 – the burn severity map and report from lab 6, due <strong>at the start of lab 7</strong> (date and time above). One .pdf or .docx report written to the template below, with the link to your saved script.',
    submit=[
      'Your fire: start and end dates from FIRMS hotspots; cloud-free pre- and post-fire Sentinel-2 dates from Copernicus Browser; the perimeter from EFFIS or Copernicus EMS.',
      'Run the burn severity script on <code>COPERNICUS/S2_SR_HARMONIZED</code> with your pre and post windows and your AOI; check in the Console how many images were found in each window.',
      'Classify dNBR with the USGS thresholds (−250, −100, 100, 270, 440, 660 on the × 1000 scale), add a legend and compute the area per class in hectares.',
      'Compare the perimeter with EFFIS or EMS: where do they disagree and why (clouds, phenology, agricultural fields)?',
      'Export the severity map as GeoTIFF (scale 20 m) and write the report with the checklist of lesson page 3.',
      'Optional: an NDVI or NBR time series over the perimeter for the years after the fire (recovery).'],
    specific={'Data': ['FIRMS timeline (first and last hotspot), pre and post windows and the number of Sentinel-2 images in each', 'the band used for NIR (B8 or B8A) and SWIR2 (B12); EFFIS/EMS perimeter with its date'],
              'Method': ['the cloud mask, NBR and dNBR formulas, the × 1000 scaling', 'the USGS class thresholds and a remark on their origin (US forests)'],
              'Results': ['the burn severity map with the USGS legend and the perimeter overlaid', 'the area per class in hectares, summing up to the AOI area', 'the dNBR histogram over the perimeter'],
              'Validation and uncertainty': ['the comparison with the EFFIS/EMS perimeter (area inside/outside, reasons for disagreement)', 'the unburned class outside the perimeter as a check of the phenology match']},
    check='The unburned class covers the area outside the perimeter; the dNBR histogram over the perimeter has its unburned peak near 0; the sum of the class areas equals the AOI area; the script link opens in a private browser window.'),
 7: dict(cmid=434, lesson=('Application Programming Interfaces (API) for GEE', 404),
    lead='Milestone M7 – the capstone, due on the <strong>date shown above this description</strong> (confirmed in lecture 8). Pick <strong>one hazard</strong> from labs 4–6 (flood extent, landslide heatmap or burn severity) and reproduce it outside the Code Editor: as a <strong>Colab notebook</strong> (Python, geemap) with text cells, as a <strong>QGIS project</strong> with a PDF map and a short report, or in R (rgee) for volunteers. Paste the notebook link (Drive or GitHub) in the online text and upload the file(s): Moodle takes .pdf, .docx and .zip, at most two files, so pack a notebook, a QGIS project or an .html file in a .zip.',
    submit=[
      'Notebook route: the .ipynb packed in a .zip (upload) or a shared Colab/GitHub link (online text) that runs from top to bottom after <code>ee.Initialize(project=…)</code>; text cells carry the report chapters below.',
      'QGIS route: the project file (.qgz) and a PDF map from the Print Layout (title, legend, scale bar, north arrow, source line) packed in one .zip, plus a short report (.pdf or .docx) with the chapters below and the Earth Engine script link.',
      'R route (volunteers): an .Rmd or Quarto notebook rendered to .pdf (or to .html packed in a .zip), same chapters.',
      'Whatever the route: the parameters (AOI, dates, thresholds, collections), the figures (map, histogram or time series), the area numbers and a limitations section.'],
    specific={'Data': ['the hazard and event you reproduced, with the lab (4, 5 or 6) it comes from', 'collections, dates, AOI'],
              'Method': ['the workflow as code cells with a text cell before each step (what and why)', 'differences to the Code Editor version (client vs server objects, exports)'],
              'Results': ['the map as a figure in the notebook (geemap) or the PDF map (QGIS)', 'the area numbers (hectares) and, if applicable, a histogram or time series'],
              'Validation and uncertainty': ['the comparison with a reference as in the original lab (EMS, EFFIS, GFM)', 'one parameter varied and its effect']},
    check='A colleague can open your notebook or project, run all cells from top to bottom after <code>ee.Initialize(project=…)</code> (or <code>ee_Initialize()</code>) and obtain the same map and numbers; every figure has a caption; the limitations section exists.'),
}

# M5 extra: landslide events for testing the heatmap script, beyond the paper's cases. Facts and inventories checked
# 13.12.2026 against the cited sources; AOI boxes, UTM codes and date windows are suggested starting points (not run in GEE).
# (event, aoi [W, S, E, N], EPSG, windows, reference inventory, watch out for)
LANDSLIDE_SITES = [
 ('<strong>Kaikōura, New Zealand</strong> – earthquake Mw 7.8, 13 Nov 2016 11:02 UTC (14 Nov local); ~30,000 landslides',
  '[173.13, -42.57, 173.87, -42.03]', 32759, 'PRE 2016-01-01 → 2016-11-12<br>POST 2016-11-14 → 2016-12-15',
  'GNS Science Kaikōura 2016 landslide inventory; Massey et al. 2018, <a href="https://doi.org/10.1785/0120170305">BSSA</a>',
  'surface rupture and coastal uplift also show as change; possible winter snow in the pre-event stack'),
 ('<strong>Puerto Rico</strong> – Hurricane María, landfall 20 Sep 2017; up to ~965 mm of rain; ~71,000 landslides',
  '[-66.79, 18.02, -66.21, 18.38]', 32619, 'PRE 2017-01-01 → 2017-09-05<br>POST 2017-09-21 → 2017-10-20',
  'Hughes et al. 2019, USGS data release <a href="https://doi.org/10.5066/P9BVMD74">10.5066/P9BVMD74</a>',
  'end the pre-event stack before Hurricane Irma (~6 Sep); wind stripped leaves from the forest everywhere, so VH drops outside landslides too'),
 ('<strong>Papua New Guinea highlands</strong> – earthquake Mw 7.5, 25 Feb 2018 17:44 UTC; ~11,600 landslides',
  '[142.48, -6.34, 143.02, -5.80]', 32754, 'PRE 2017-03-01 → 2018-02-24<br>POST 2018-02-26 → 2018-03-12',
  'Tanyaş et al., DANS <a href="https://doi.org/10.17026/DANS-ZPM-A2NN">10.17026/DANS-ZPM-A2NN</a>',
  'the best Sentinel-1 stack of these eight; aftershocks and rain kept adding landslides – keep the post-event window short; persistent cloud, so radar beats optical'),
 ('<strong>Emilia-Romagna, Italy</strong> – rainfall 1–3 and 16–17 May 2023 (~200 mm each); ~81,000 landslides',
  '[11.55, 43.97, 12.05, 44.33]', 32632, 'PRE 2022-06-01 → 2023-04-30<br>POST 2023-05-18 → 2023-06-15',
  'RER2023: Berti et al. 2025, <a href="https://doi.org/10.5194/essd-17-1055-2025">ESSD</a>; Copernicus EMS EMSR664, EMSN156',
  'the European case; most landslides are smaller than one 10 m pixel; flooded lowlands need the slope mask; spring crop changes add noise'),
 ('<strong>São Sebastião, Brazil</strong> – rainfall 18–19 Feb 2023 (683 mm in less than 15 h); ~1,100 landslides',
  '[-45.80, -23.84, -45.50, -23.70]', 32723, 'PRE 2022-03-01 → 2023-02-17<br>POST 2023-02-20 → 2023-03-20',
  'Coelho et al. 2024, <a href="https://doi.org/10.1590/2317-4889202420240006">Brazilian Journal of Geology</a>; data on Zenodo (10.5281/zenodo.11120078)',
  'small landslides on the steep Serra do Mar; narrow urban strip along the coast; only one descending track'),
 ('<strong>Noto Peninsula, Japan</strong> – earthquake Mw 7.5, 1 Jan 2024 07:10 UTC; ≥ 2,300 landslides',
  '[136.75, 37.25, 137.30, 37.55]', 32653, 'PRE 2023-04-01 → 2023-11-30<br>POST 2024-01-02 → 2024-02-15<br>(or POST 2024-04-01 → 2024-05-31)',
  'GSI Japan slope-failure data; Wang et al. 2025, <a href="https://doi.org/10.1007/s11069-025-07528-1">Natural Hazards</a>',
  'winter snow in the post-event stack gives false detections – compare with the spring window; coastal uplift; ascending data only after the event'),
 ('<strong>Hualien, Taiwan</strong> – earthquake Mw 7.4, 2 Apr 2024 23:58 UTC (3 Apr local); ~7,000 landslides',
  '[121.30, 23.97, 121.70, 24.33]', 32651, 'PRE 2023-04-01 → 2024-04-01<br>POST 2024-04-03 → 2024-05-01',
  'Nava et al. 2025, <a href="https://nhess.copernicus.org/articles/25/2371/2025/">NHESS</a>; data on Zenodo (10.5281/zenodo.11519683)',
  'deep gorges of Taroko: strong layover and radar shadow; many rockfall scars existed before the event; mask Hualien city'),
 ('<strong>Western North Carolina, USA</strong> – Hurricane Helene, 23–27 Sep 2024 (up to ~850 mm); ~2,200 landslides',
  '[-82.63, 35.23, -81.97, 35.77]', 32617, 'PRE 2024-05-15 → 2024-09-22<br>POST 2024-09-28 → 2024-10-25',
  'Burgi et al. 2025, USGS preliminary inventory <a href="https://doi.org/10.5066/P14CHGKS">10.5066/P14CHGKS</a>',
  'deciduous forest: keep both stacks in the leaf-on season; only one ascending track; wind-thrown trees and floods also change VH'),
]

def sites_html():
    # keep each date range on one line; the column is narrow on small screens
    nowrap = lambda w: '<br>'.join(f'<span style="white-space:nowrap">{x}</span>' for x in w.split('<br>'))
    rows = ''.join(f'<tr><td>{ev}</td><td><code>{aoi}</code><br><code>EPSG:{epsg}</code></td><td>{nowrap(win)}</td><td>{ref}</td><td>{watch}</td></tr>'
                   for ev, aoi, epsg, win, ref, watch in LANDSLIDE_SITES)
    return ('<div class="iot-material-callout">\n<p class="iot-material-callout-title">Extra: eight events for testing the landslide script</p>\n'
            '<p>Need an event for lab 5 or for this note? Besides the cases of Handwerger et al. (2022) you can use one of these: each has a known date and a public reference inventory. '
            'Copy the AOI box into <code>aoi</code> (<code>ee.Geometry.Rectangle([W, S, E, N])</code>) and the dates into <code>PRE_START</code> … <code>POST_END</code>. '
            '<code>GRID_CRS</code> is computed from the AOI centre: check that the code printed in the Console matches the EPSG code in the table. '
            'The boxes and windows are starting points, not tested answers: print the number of Sentinel-1 scenes in each window first, and start with a smaller box over the densest area – a 60 × 60 km box at 10 m is slow.</p>\n'
            '<table class="iot-material-table"><thead><tr><th>Event</th><th><code>aoi</code> [W, S, E, N] and <code>GRID_CRS</code></th>'
            f'<th>Suggested windows</th><th>Reference inventory</th><th>Watch out for</th></tr></thead><tbody>{rows}</tbody></table>\n'
            '<p>More events: the list of Copernicus EMS activations, <a href="https://mapping.emergency.copernicus.eu/activations/">mapping.emergency.copernicus.eu/activations</a> (filter <em>Mass movement</em>). '
            'EMS maps only the areas it was asked to map, so it is a reference, not a complete inventory.</p>\n</div>')

# One-page note (M2, M5): four blocks; the milestone items of the report chapters are reused inside them.
NOTE_BLOCKS = [
    ('Header', 'event or area, dates, your name, the link to the saved script (test it in a private browser window)', []),
    ('Parameter and area table', 'one table with the data and the parameters you used and the resulting numbers', ['Data', 'Method']),
    ('One figure', 'the map with legend, scale bar and source line, and a caption', ['Results']),
    ('Five sentences', 'why these thresholds, what the check showed, and the limitations of the map', ['Validation and uncertainty']),
]

# The same rubric for every homework (100 points).
RUBRIC = [
    ('Reproducible script', 30, 'the link (or notebook / project) opens in a private browser window and gives the same map and numbers; the parameters in the text are the ones in the code'),
    ('Maps and figures', 30, 'legend, scale bar, title with the event or area and the dates, source line, numbered caption; readable classes'),
    ('Numbers', 20, 'areas in hectares, tables, accuracies or counts – complete and consistent (class areas sum up to the AOI)'),
    ('Validation and limitations', 20, 'the check or comparison the milestone asks for, the thresholds justified, the limitations stated honestly'),
]

def note_html(spec):
    items = []
    for title, desc, chapters in NOTE_BLOCKS:
        sub = [s for c in chapters for s in spec['specific'].get(c, [])]
        subhtml = ('<ul class="iot-material-list">' + ''.join(f'<li>{s}</li>' for s in sub) + '</ul>') if sub else ''
        items.append(f'<li><strong>{title}</strong> – {desc}.{subhtml}</li>')
    return ('<div class="iot-material-callout">\n<p class="iot-material-callout-title">Note template – one page</p>\n'
            '<p>One page (.pdf or .docx), these four blocks in this order. Milestones M3, M4 and M6 are full reports; this one is a short note.</p>\n'
            '<ol class="iot-material-list">\n' + '\n'.join(items) + '\n</ol>\n</div>')

def rubric_html():
    rows = ''.join(f'<tr><td>{c}</td><td>{pts}</td><td>{d}</td></tr>' for c, pts, d in RUBRIC)
    return ('<div class="iot-material-callout">\n<p class="iot-material-callout-title">How it is marked (100 points)</p>\n'
            '<table class="iot-material-table"><thead><tr><th>Criterion</th><th>Points</th><th>What earns the points</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>\n<p>The same four criteria apply to every homework, the notes and the reports alike.</p>\n</div>')

def template_html(spec):
    items = []
    for i, (title, desc) in enumerate(CHAPTERS, 1):
        sub = spec['specific'].get(title, [])
        subhtml = ('<ul class="iot-material-list">' + ''.join(f'<li>{s}</li>' for s in sub) + '</ul>') if sub else ''
        items.append(f'<li><strong>{title}</strong> – {desc}.{subhtml}</li>')
    return ('<div class="iot-material-callout">\n<p class="iot-material-callout-title">Report template – the chapters of your report</p>\n'
            '<p>Use these headings in this order (3–6 pages; maps as numbered figures with captions). The same chapters are used for the reports M3, M4, M6 and M7 (M2 and M5 are one-page notes).</p>\n'
            '<ol class="iot-material-list">\n' + '\n'.join(items) + '\n</ol>\n</div>')

for n, a in ASSIGN.items():
    lname, lcm = a['lesson']
    body = ['<div class="iot-material iot-material--page" data-iot-material="v1">',
            f'<p class="iot-material-lead">{a["lead"]}</p>',
            '<div class="iot-material-callout iot-material-callout--task">', '<p class="iot-material-callout-title">What to submit</p>',
            '<ol class="iot-material-list">', *[f'<li>{s}</li>' for s in a['submit']], '</ol>',
            f'<p>The step-by-step instructions are in the lesson <a href="{mod("lesson", lcm)}">{esc(lname)}</a>.</p>', '</div>',
            note_html(a) if a.get('kind') == 'note' else template_html(a),
            rubric_html(),
            a.get('extra', ''),
            '<div class="iot-material-callout iot-material-callout--check">', '<p class="iot-material-callout-title">Before you upload</p>',
            f'<p>{a["check"]}</p>', '</div>',
            *([sites_html()] if a.get('appendix') == 'SITES' else []), '</div>']
    (OUT / f's{n}-assign-{a["cmid"]}.intro.html').write_text('\n'.join(body) + '\n', encoding='utf-8', newline='\n')
    print('written', f's{n}-assign-{a["cmid"]}.intro.html')
