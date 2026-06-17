import leafmap
import webbrowser

m = leafmap.Map(center=[47.6061, -122.3328], zoom = 10)

m.add_basemap("Esri.WorldImagery")

m.to_html("map.html")
webbrowser.open("map.html")