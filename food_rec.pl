food(burger, meat, low, bigger_child).
food(pizza, meat, middle, bigger_child).
food(french_fries, salty, low, child).
food(shrimps, sea, middle, man).
food(fried_chicken, spicy, low, young_man).
food(mussels, sea, high, man).
food(tom_yum, chinese, middle, young_man).
food(cake, sweet, middle, child).
food(salad, diet, middle, man).

isChildish(Food) :- food(Food,_,_,child).
isBiggerChildish(Food) :- food(Food,_,_,bigger_child);food(french_fries,_,_,_);food(cake,_,_,_).
isForYoungMen(Food) :- food(Food,_,_,young_man);food(pizza,_,_,_);food(burger,_,_,_);food(mussels,_,_,_);food(cake,_,_,_).
isForMen(Food) :- food(Food,_,_,man);food(shrimps,_,_,_);food(cake,_,_,_).
