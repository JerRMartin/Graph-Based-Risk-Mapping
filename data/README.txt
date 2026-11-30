DATASETS - Graph-Based Risk Mapping (Group 6, CAI 6107 Fall 2026)
==================================================================

All data are public and included in this repository, exactly as downloaded. No preprocessing is
applied before the notebook: every filter, projection, join and derived quantity happens in
notebooks/notebook.ipynb (Sections 1-5), so the paper's numbers come straight from these files.

1. Florida Panther Telemetry
   File:      data/Florida_Panther_Telemetry.csv  (12.7 MB; 112,802 rows x 11 columns)
              (geoJSON/Florida_Panther_Telemetry.geojson holds the same records with point
              geometry; it is not read by the notebook)
   Source:    Florida Fish and Wildlife Conservation Commission (FWC), aerial VHF telemetry
              https://geodata.myfwc.com/datasets/myfwc::florida-panther-telemetry/about
   Version:   records last edited 2025-08-22; accessed 2 October 2026
   Content:   one radio-collar fix per row; 276 panthers; fixes from 1981-02-23 to 2025-01-16.
              Columns: X, Y, OBJECTID, FLGTDATE (flight date), CATNUMBER (panther ID), TIME,
              UTM83EAST, UTM83NORTH (NAD83 / UTM 17N, metres), AGENCY, COMMENTS, last_edited_date
   Used for:  movement steps and movement edges, and the five telemetry node features

2. Florida Panther Mortality
   Files:     data/Florida_Panther_Mortality.csv       (123 KB; 691 rows x 15 columns)
              geoJSON/Florida_Panther_Mortality.geojson (288 KB; same 691 records, EPSG:4326 points)
   Source:    FWC
              https://geodata.myfwc.com/datasets/myfwc::florida-panther-mortality/about
   Version:   records last edited 2025-08-22; accessed 2 October 2026
   Content:   one recorded panther death per row, 1949-2025; 461 have CAUSE = "Vehicular trauma".
              Columns: X, Y, OBJECTID, PANTHERID, SEX, AGE, LOCATION, CAUSE, YEAR, Date, PANTHERID2,
              MORTID, AGE_UNITS, COUNTY, last_edited_date
   Used for:  the target variable (below). The CSV feeds the exploratory plots; the GeoJSON feeds all
              spatial work.

3. FDOT LRS Routes with Measures (layer basemap_route_road)
   Files:     LRS Routes with Measures TDA/basemap_route_road.* (shapefile, 24.5 MB; 18,405 routes x 15
              attribute columns; EPSG:26917)
   Source:    Florida Department of Transportation, Transportation Data & Analytics
              https://gis-fdot.opendata.arcgis.com/datasets/fdot::lrs-routes-with-measures-tda/about
   Version:   feature class created 2026-08-31 (shapefile metadata); accessed 2 October 2026
   Content:   State road routes at 1:24,000. Columns used: COUNTYNM (county name), RD_STATUS
              (road status), and the route geometry
   Used for:  road-segment nodes, physical-adjacency edges, segment length and road-status features

4. FDOT Statewide Wildlife Crossings Public (January 2026)
   File:      geoJSON/FDOT_Wildlife_Crossings.geojson (379 KB; 463 points x 26 attribute columns;
              EPSG:4326)
   Source:    FDOT Office of Environmental Management, saved from the public feature service
              https://services1.arcgis.com/O1JpcwDW8sjYuddV/arcgis/rest/services/fdot_wildlife_crossings_view/FeatureServer/0/query?where=1%3D1&outFields=*&outSR=4326&f=geojson
              (item page: https://www.arcgis.com/home/item.html?id=e75ddab066394a2b97d49cbb33ac01ff)
   Version:   January 2026 public release; accessed 29 November 2026
   Content:   existing, under-construction and planned crossings; columns include STATUS, COUNTY,
              TARGET_SPECIES, CROSSING_TYPE
   Used for:  evaluation only (Risk Ranking), never as a model input

Processing done in the notebook (not before it)
- Study scope: fixes and deaths from 2000 onward; deaths with CAUSE = "Vehicular trauma" in Collier,
  Hendry, Lee and Glades counties; routes in those four counties. In scope: 63,170 fixes from 219
  panthers, 399 deaths, 765 routes (3,838 km).
- Everything is reprojected to EPSG:26917 (NAD83 / UTM 17N, metres).
- Routes are split at every intersection into N = 2,631 road segments, the graph's nodes.

Features (13 per road segment, computed in the notebook)
- Telemetry (5): crossing frequency (movement steps crossing the segment), fixes within 500 m, fixes
  within 2 km, distinct panthers within 2 km, distance to the nearest fix.
- Road (8): segment length, and road status as 7 one-hot columns.

Target variable
- y = 1 if a recorded vehicular death (in scope) lies within b metres of the segment, else 0.
  Main results use b = 100 m (163 positive segments of 2,631, 6.2%); b = 250 m and 500 m are
  sensitivity checks.
