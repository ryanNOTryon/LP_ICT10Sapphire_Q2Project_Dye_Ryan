#main.py
from pyscript import document, display

def candidate_checker(e):
	club_members = [Juan Domingo, Alberto Jose, Bob Bobert, Adrian Enrique, Chris McChrisface, McDonald Jolibee, Oinky Sploinky, Sheldon Cooper, Billy Sparks, Tam Nguyen, Juanito Lakarin, Restituto Fruto, Ligaya Anonuevo, Francisco Portero]
	f_name = document.getElementById('first_name').value
	l_name = document.getElementById('last_name').value
	candidate = f_name + ' ' + l_name
	member_checker = candidate.lower() in club_members
	messages = (
		f'Sorry {candidate}, your name is not on the list.',
		f'Congratulations {candidate}! You are now part of the ICT club.'
	)  # 0 and 1, True or False
	document.getElementById('result').innerHTML = messages[member_checker]

def result_checker(e):
	document.getElementById('output').innerHTML = " "
	grade7 = {'Juan Domingo', 'Alberto Jose', 'Bob Bobert'}
	grade8 = {'Adrian Enrique', 'Chris McChrisface', 'McDonald Jolibee', 'Oinky Sploinky'}
	grade9 = {'Sheldon Cooper', 'Billy Sparks', 'Tam Nguyen'}
	grade10 = {'Juanito Lakarin', 'Restituto Fruto', 'Ligaya Anonuevo', 'Francisco Portero'}
	first_name = document.getElementById('first_name').value
	last_name = document.getElementById('last_name').value
	new_members = first_name + " " + last_name
	new_members_set = {new_members}
	all_members = grade7 | grade8 | grade9 | grade10 | new_members_set
	total_members = len(all_members)
	members_list = "<br>".join(sorted(all_members))
	document.getElementById('output').innerHTML = f'All members:<br> {members_list}'
	display(f'Total members: {total_members}', target='output')

# Skills test - 2nd Quarter
from pyscript import display, document
non_metals = {
	# insert the non-metal elements here
}

def element_checker(e):
	document.getElementById('result').innerHTML = " "
	element1 = document.getElementById('element_name').value.strip().title()
	# Using .get() - no if statement
	result = non_metals.get(
		element1,
		("Element not found", "-", "-")
	)
	document.getElementById('result').innerHTML = f"""
	<b>Symbol:</b> {element1}<br>
	<b>Element:</b> {result[0]}<br>
	<b>Atomic Number:</b> {result[1]}<br>
	<b>Atomic Mass:</b> {result[2]}
	"""