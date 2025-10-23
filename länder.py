länder = {"Sverige": [], "Norge": [], "Finland": [], "Danmark": [], "Island": []}

class Stad:
    def __init__(self, namn: str, population: int, area: float, huvudstad: bool): # None
        self.namn = namn        
        self.population = population
        self.area = area
        self.huvudstad = huvudstad

def visa_länder_alphabetiskt(länder):
    return sorted(länder)
    
    





stockholm = Stad("Stockholm",1652895, 435.08, True)
göteborg = Stad("Göteborg", 674529, 271.55, False)
malmö = Stad("Malmö", 339316, 80.67, False)

oslo = Stad("Oslo", 580000, 454, True)
bergen = Stad("Bergen", 294000, 455, False)

helsingfors = Stad("Helsingfors", 1305893, 682.91, True)
tampere = Stad("Tampere", 341696, 27937, False)



länder["Sverige"] = [stockholm, göteborg, malmö]
länder["Norge"] = [oslo, bergen]




