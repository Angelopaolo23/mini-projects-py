import colorgram

colors_hirst = colorgram.extract('SpotPainting04.jpeg', 30)
tup_list_rgb = []
for position in range(30):
    each_color = colors_hirst[position]
    rgb = each_color.rgb
    r = each_color.rgb.r
    g = each_color.rgb.g
    b = each_color.rgb.b
    color_tuple = (r, g, b)
    tup_list_rgb.append(color_tuple)

print(tup_list_rgb)