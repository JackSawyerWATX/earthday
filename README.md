# Leafmap Interactive Map Generator

This is a simple Python project that uses Leafmap to generate an interactive map, export it as an HTML file, and open it in the browser.

## Project Structure

run.py  
map.html (generated after running the script)  
README.md  

## What It Does

- Creates an interactive Leafmap map
- Centers the map on a given latitude and longitude
- Adds Esri World Imagery basemap
- Saves the map as an HTML file (map.html)
- Opens the map automatically in your default browser

## Usage

Run the script:

python run.py

## Example Code (run.py)

import leafmap
import webbrowser

m = leafmap.Map(center=[47.6061, -122.3328], zoom=10)
m.add_basemap("Esri.WorldImagery")

m.to_html("map.html")

webbrowser.open_new_tab("map.html")

## Requirements

You need the following Python packages installed:

leafmap  
ipyleaflet  

Install them with:

pip install leafmap ipyleaflet

## Output

After running the script, a file named map.html will be created.

Open it in any browser to view the interactive map.

## Notes

- This is a lightweight script-based project
- No framework or build system required
- Best used for quick geospatial visualization and testing