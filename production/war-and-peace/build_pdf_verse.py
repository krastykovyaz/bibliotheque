# publish_to_site.py runs this file name instead of the shared build_pdf.py: War and Peace is printed in volumes by build_pdf_war.py
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pdf_war.py"), run_name="__main__")
