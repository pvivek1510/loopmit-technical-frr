import collections
import math
import sys

sys.path.insert(0, 'work/pydeps')
import osmium


def km(a, b):
    lat1, lon1 = math.radians(a.lat), math.radians(a.lon)
    lat2, lon2 = math.radians(b.lat), math.radians(b.lon)
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 12742 * math.asin(min(1, math.sqrt(h)))


class Count(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.rows = collections.Counter()
        self.lengths = collections.Counter()
        self.cells = collections.defaultdict(set)
        self.rail_km = 0.0

    def way(self, w):
        if w.tags.get('railway') != 'rail':
            return
        if w.tags.get('service') in ('yard', 'siding', 'spur', 'crossover'):
            return
        nodes = [n.location for n in w.nodes if n.location.valid()]
        if len(nodes) < 2:
            return
        length = sum(km(a, b) for a, b in zip(nodes, nodes[1:]))
        self.rail_km += length
        bridge = w.tags.get('bridge')
        tunnel = w.tags.get('tunnel')
        if tunnel and tunnel != 'no':
            label = 'tunnel'
        elif bridge and bridge != 'no':
            label = 'bridge:' + bridge
        else:
            label = 'surface_or_unlabelled'
        self.rows[label] += 1
        self.lengths[label] += length
        lat = sum(n.lat for n in nodes) / len(nodes)
        lon = sum(n.lon for n in nodes) / len(nodes)
        self.cells[label].add((int(lat), int(lon)))


c = Count()
c.apply_file('work/data/western-zone.osm.pbf', locations=True)
print('rail_km_all', round(c.rail_km, 1))
for key in sorted(c.rows):
    print(key, 'ways', c.rows[key], 'km', round(c.lengths[key], 1), '1deg_cells', len(c.cells[key]))
