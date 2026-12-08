BUILD ?= build
CFLAGS ?= -O2 -Wall -Wextra

.PHONY: all
all: $(BUILD)/shaddai-console $(BUILD)/shaddai-pixels.so

$(BUILD)/shaddai-console: console.c
	mkdir -p "$(dir $@)"
	@set -e; temporary="$@.$$$$"; trap 'rm -f "$$temporary"' EXIT; \
	    $(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -o "$$temporary" "$<" $(LDLIBS); \
	    mv -f "$$temporary" "$@"

$(BUILD)/shaddai-pixels.so: pixels.c kms.c drm_uapi.h
	mkdir -p "$(dir $@)"
	@set -e; temporary="$@.$$$$"; trap 'rm -f "$$temporary"' EXIT; \
	    $(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -std=c99 -fPIC -shared -o "$$temporary" $(filter %.c,$^) $(LDLIBS); \
	    mv -f "$$temporary" "$@"
