import numpy as np
def translate_object(points, tx, ty):

	translation = np.array([tx, ty])
	new_lst = []
	for row in points :
		new_lst.append((np.array(row) + translation).tolist())
	return new_lst