""" entry point for pygame minx """
import sys;sys.dont_write_bytecode=True
from pyminxIHM.pg_view_factory import PGMinxViewFactory

TYPE: str = sys.argv[1] if len(sys.argv) > 1 else "megaminx"

facto_pg = PGMinxViewFactory()
pg_view = facto_pg.make(TYPE)

pg_view.run()
