class book:
	def __init__(self, title,pages ):
		self.title=title;
		self._pages=pages;
	def get_pages(self):
		return self._pages
	def set_pages(self,new_pages):
		if new_pages>0:
			self._pages=new_pages
		else:
			print("The pages requesting for are nt valid")
class primary_book(book):
	pass
class secondary_book(book):
	pass

primary_book=primary_book("The pearl",296)
secondary_book=secondary_book("Artists re-unite",400)
print(primary_book.title)
print(primary_book.get_pages())
print (primary_book._pages)
print(secondary_book.title)
print(secondary_book.get_pages())