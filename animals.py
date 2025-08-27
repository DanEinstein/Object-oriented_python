class motorcycle:
	def move():
		return "100km/hr"
class subaru:
	def move():
		return "150km/hr"
class GTR :
	def move():
		return "200km/hr"
for vehicle in[motorcycle,subaru,GTR]:
	print(vehicle.move())
