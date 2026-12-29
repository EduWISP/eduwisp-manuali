# Genera guide rapide e manuali (PDF, ODT, DOCX) dalle guide e dalle pagine del sito.
# DOCS: copia locale del repository EduWISP/docs.
DOCS ?= ../docs
B := build
CHROME ?= $(shell command -v google-chrome || command -v chromium || command -v chromium-browser)

all:
	rm -rf $(B) && mkdir -p $(B)/md
	python3 componi.py $(DOCS) $(B)/md
	@for f in $(B)/md/*/*.md; do \
	  l=$$(basename $$(dirname $$f)); n=$$(basename $$f .md); o=$(B)/$$l; mkdir -p $$o; \
	  case $$n in manuale-*) T="--toc --toc-depth=2 --number-sections";; *) T="";; esac; \
	  pandoc $$f -o $$o/$$n.odt $$T; pandoc $$f -o $$o/$$n.docx $$T; \
	  case $$n in manuale-*) C=stile/manuale.css;; *) C=stile/guida.css;; esac; \
	  pandoc $$f -s --embed-resources --css stile/manuale.css --css $$C $$T -M lang=$$l -M pagetitle=EduWISP \
	    -o $$o/$$n.html 2>/dev/null; \
	  "$(CHROME)" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=$$o/$$n.pdf file://$(CURDIR)/$$o/$$n.html >/dev/null 2>&1; \
	  rm -f $$o/$$n.html; echo "$$o/$$n"; \
	done

clean:
	rm -rf $(B)

.PHONY: all clean
