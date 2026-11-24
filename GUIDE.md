SAVE - RECORD REGISTER GUIDE
============================

Run every command from the project folder:  python cli.py <command> ...
Data is stored in:  C:\Users\<you>\.register\register.db
Use a different database file:  python cli.py --db mydata.db <command> ...

Each record has: id, name, category, status (active/inactive), create_at.


1. add - create a record
   python cli.py add NAME --category CATEGORY
   Example:  python cli.py add apple --category fruit
   Example:  python cli.py add "red car" --category vehicle
   Notes: --category is required. Use quotes if the name has spaces.

2. list - show records
   python cli.py list
   python cli.py list --status active         (active or inactive)
   python cli.py list --category fruit
   python cli.py list --search app            (part of the name)
   Filters can be combined.

3. activate / deactivate - change status
   python cli.py activate 1
   python cli.py deactivate 1
   The number is the id shown by 'list'.

4. delete - remove one record
   python cli.py delete 1

5. delete-all - remove EVERY record
   python cli.py delete-all          (asks you to type "yes")
   python cli.py delete-all --yes    (no question - careful!)

6. export - save records to a CSV file
   python cli.py export records.csv
   python cli.py export records.csv --status active --category fruit

7. teach - show this guide
   python cli.py teach               (whole guide)
   python cli.py teach add           (only the section for one command)


Common errors
-------------
error: no record with id 99          -> that id does not exist, check 'list'
error: name and category cannot be empty
the following arguments are required: --category   -> add --category ...
