""" entry point for pygame """
import sys;sys.dont_write_bytecode=True
from pyrubikIHM.pg_view_factory import PGViewFactory

SIZE: int = int(sys.argv[1]) if len(sys.argv) > 1 else 3

facto_pg = PGViewFactory()
pg_view = facto_pg.make(SIZE)
        
pg_view.run()
