{#! fingerprint: 30287082b0bbe707 !#}
{#! sources: src:src/application/instruments/scope_editor_keys.cpp; src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu; wiki:Controls !#}
MENU cycles channel settings lets a short press of {{ key("MENU") }} change a channel setting without opening its list. With it
On, a short press of {{ key("MENU") }} in the channel menu, on the Channel, Coupling, Type or Probe row, moves that row to its next
choice. For a voltage probe it cycles through the most common ratios, 1:1, 10:1 and 100:1, and for a current clamp through its three scales.

**When to change it.** Turn it on when you change channels, coupling or the probe ratio often and want to do it with one
key.

**The choices.** {{ says("Off") }} (the default) and {{ says("On") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "MENU cycles channel settings") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The row flips to the other choice at once.

To go back, press {{ key("MENU") }} on the row again.
