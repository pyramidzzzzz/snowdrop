# just put the material symbols svg pack from npm
# @material-symbols/svg-500 on the project folder
# and run this script
# -- gray

from pathlib import Path

roundeds = Path("node_modules/@material-symbols/svg-500/rounded")
drawables = Path("shared/src/commonMain/composeResources/drawable")

specific_icons = {
    "tooth": "dentistry",
    "account_circle_filled": "account_circle-fill",
    "arrow_back_24": "arrow_back",
    "bookmark_filled": "bookmark-fill",
    "explore_filled": "explore-fill",
    "home_filled": "home-fill",
    "image_24": "image",
    "notifications_active_24": "notifications_active",
    "notifications_filled": "notifications-fill",
    "poll": "bar_chart",
    "star_filled": "star-fill",
}

files = list(drawables.glob("icon_*_*.xml"))

for file in files:
    name = file.stem

    if name.endswith("_20px"):
        size = 20
        icon_name = name[len("icon_"):-len("_20px")]
    elif name.endswith("_24px"):
        size = 24
        icon_name = name[len("icon_"):-len("_24px")]
    else:
        size = 24
        icon_name = name[len("icon_"):-len("_24")]

    if icon_name in specific_icons:
        icon_name = specific_icons[icon_name]

    svg_file = roundeds / (icon_name + ".svg")
    svg_text = open(svg_file, "r", encoding="utf-8").read()

    start = svg_text.find('viewBox="') + len('viewBox="')
    end = svg_text.find('"', start)
    viewbox = svg_text[start:end]
    width, height = viewbox.split()[2], viewbox.split()[3]

    start = svg_text.find(' d="') + len(' d="')
    end = svg_text.find('"', start)
    path_data = svg_text[start:end]

    xml_text = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width=\"""" + str(size) + """dp"
    android:height=\"""" + str(size) + """dp"
    android:viewportWidth=\"""" + width + """"
    android:viewportHeight=\"""" + height + """"
    android:tint="?attr/colorControlNormal">
  <group android:translateY=\"""" + height + """">
    <path
        android:fillColor="#000000"
        android:pathData=\"""" + path_data + """"/>
  </group>
</vector>\n"""

    print("converting", icon_name, "to", file.name)
    output_file = open(file, "w", encoding="utf-8")
    output_file.write(xml_text)
    output_file.close()
