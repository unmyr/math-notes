BASE_DIR=../../..
DOC_ROOT=../..

DEST_DIR=$(BASE_DIR)/dist
DEST_SUBDIR=$(DEST_DIR)/books/微分幾何入門
SRC_IMAGES_DIR=$(IMAGES_DIR)
DST_IMAGES_DIR=$(DEST_SUBDIR)/$(IMAGES_DIR)

include $(DOC_ROOT)/asciidoc.mk

HTML_LIST=\
$(DEST_SUBDIR)/chap01_manifold.html \
$(DEST_SUBDIR)/chap02_1.html \
$(DEST_SUBDIR)/chap02_2_2.html \
$(DEST_SUBDIR)/chap02_2_3.html \
$(DEST_SUBDIR)/chap02_2_4.html \
$(DEST_SUBDIR)/chap02_2_5_ex02_12.html \
$(DEST_SUBDIR)/chap02_2_5_ex02_13.html \
$(DEST_SUBDIR)/chap02_2_5_ex02_14.html \
$(DEST_SUBDIR)/chap02_2_5_ex02_15.html \
$(DEST_SUBDIR)/chap02_2_5.html \
$(DEST_SUBDIR)/chap02_3_1.html \
$(DEST_SUBDIR)/chap02_3_3.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_18.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_19.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_20.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_21.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_22.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_23.html \
$(DEST_SUBDIR)/chap02_3_4_ex02_24.html \
$(DEST_SUBDIR)/chap02_3_4.html \
$(DEST_SUBDIR)/chap02_differential_form.html \
$(DEST_SUBDIR)/index.html

SUB_TARGETS=

.PHONY: adoc $(SUB_TARGETS)

adoc: mkdir_and_copy $(HTML_LIST) $(SUB_TARGETS)

mkdir_and_copy:
	mkdir -p $(DEST_SUBDIR)
	test ! -d $(SRC_IMAGES_DIR) || test -d $(DST_IMAGES_DIR) || mkdir $(DST_IMAGES_DIR)
	test ! -d $(DST_IMAGES_DIR) || cp $(CP_OPTS) $(SRC_IMAGES_DIR)/* $(DST_IMAGES_DIR)/

$(DEST_SUBDIR)/chap01_manifold.html: chap01_manifold.adoc $(DOC_ROOT)/attrs.adoc header.adoc js/chap01_01_14_vector_field.js
	asciidoctor --trace $(AD_OPTS_HTML5_ROUGE) -o "$@" "$<"

$(DEST_SUBDIR)/chap02_3_1.html: chap02_3_1.adoc $(DOC_ROOT)/attrs.adoc header.adoc js/chap02_3_1_exp_neg_inv_x_piecewise.js js/chap02_3_1_smooth_transition_pi_3pi_over_2.js
	asciidoctor --trace $(AD_OPTS_HTML5_ROUGE) -o "$@" "$<"

$(DEST_SUBDIR)/%.html: %.adoc $(DOC_ROOT)/attrs.adoc header.adoc
	asciidoctor --trace $(AD_OPTS_HTML5_ROUGE) -o "$@" "$<"
