#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'concepts.py', 'oop_details = """\nThis project demonstrates Object-Oriented Programming in multiple ways:\n\n1. Inheritance → ModelBase is inherited by ImageGenModel and ImageDetectModel.\n2. Encapsulation → Model identifiers are hidden using __model attributes.\n3. Polymorphism → Both subclasses redefine execute() differently.\n4. Method Overriding → Abstract execute() is overridden in each subclass.\n5. Decorators → Additional decorators are provided in tools.py.\n\nThese OOP concepts are applied within a Tkinter GUI that integrates Hugging Face models.\n"""\n')

