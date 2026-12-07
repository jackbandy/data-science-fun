# Sources — rara-avis

NOTICE: this folder's video and these notes were made by an LLM coding agent in December 2026.

- **rara-avis-orbit.mp4**: a seamless 72-second loop (three slow orbits) of a 3D simulation of *Rara Avis* (2001) by Ralph Helmick and Stuart Schecter, a suspended sculpture at Chicago Midway International Airport. It is a simulation, not footage of the artwork: for projection it is rendered on white, with the bird flying back-up and climbing gently (nose 8° to 32° above level, a different angle on each of the three orbits) while the camera circles it from slightly above, in the slide theme's Orange Line orange (`$orange` #f9461c, shaded to `$orange-dark` #c83214) rather than the sculpture's red. It plays behind the final-exam title slide (`docs/slides/final.qmd`). It is rendered from the interactive model in `sandbox/rara-avis/index.html` by the steps in `sandbox/rara-avis/capture_server.py`.

## What the model follows

City of Chicago, Department of Cultural Affairs and Special Events (DCASE), [“Ralph Helmick and Stuart Schecter’s Rara Avis”](https://chicago.gov/city/en/depts/dca/supp_info/chicago_s_publicartralphhelmickandstuartschectersraraavis.html):

> “Located in the Chicago Midway International Airport, Ralph Helmick and Stuart Schecter’s Rara Avis is an epic suspended sculpture poetically linking natural and manmade aviation. Comprising thousands of precisely suspended pewter elements, the artwork employs three-dimensional Pointillism. From a distance, the sculpture is a monumental cardinal, Illinois’ state bird. Upon closer examination, a perceptual shift occurs and the large avian form reveals a composition of over 2,500 small renderings of aircraft. Over 50 different aircraft are represented, ranging from Leonardo da Vinci–inspired designs and 19th-century balloons to classic passenger airliners and 21st-century spacecraft.”

[CultureNow, “Rara Avis”](https://culturenow.org/site/a61ac0e6-142a-474e-a938-7ce74b0fd97a) carries the same description and adds “Material: suspended pewter elements” and “Installed, 2001”. CultureNow lists the second artist as “Stuart Schechter” while both descriptions spell it “Schecter”; the slide follows the City of Chicago spelling.

The artists' own page, [Helmick Sculpture, “Rara Avis”](https://helmicksculpture.com/work/rara-avis), gives the size as “28’ high / 15’ wide / 15’ deep”, so the model makes the bird about as long, crest to tail, as its wingspan. That page says the cardinal is “composed of over 1800 small aircraft”, against the 2,500 the City of Chicago gives; the model keeps the City's figure.

The shape was read off these photos, which were only looked at and are not copied into this repository:

- CultureNow's six photos, © Ralph Helmick (the same six are in the gallery on the artists' page). The photo looking up the wires from below sets the plan view: broad wings with rounded ends that bulge forward past the shoulders, a pointed bell of a head and crest, and a wide tail. The photos from the floor and the mezzanine show the tail hanging steeply under the body.
- Two visitor photos in the Flickr album [“Midway public art”](https://www.flickr.com/photos/irons/albums/72157624483195190): [one looking up from under the bird](https://www.flickr.com/photos/irons/4789403504), and [one taken end-on through the terminal glass](https://www.flickr.com/photos/irons/4789403640), which shows the wings rising in a V of roughly 25° from the body to the tips, with the tail hanging below the middle.

Simplifications: the real bird hangs level overhead and is seen from below, while the video shows it in flight; eight aircraft silhouettes stand in for the 50+ types; the cardinal's outline and curvature are approximations; the wires, ceiling and weights are left out of the video so the bird stands alone.
