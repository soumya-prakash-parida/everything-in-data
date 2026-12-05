import sys, pandas as pd
print(sys.version)
print(pd.__version__)
spark.sql("SELECT current_catalog(), current_user()").show()