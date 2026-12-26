+++
title = "Settings"
description = "Change how Pawn works without editing files."
source = "docs/PORTAL.md"
commit = "65a2805"
+++

Settings are in the menu at the top right. Type in the search box to find one by name or description.

{{< shot name="settings" alt="Settings with groups on the left and fields with their current value and source" >}}

- Most changes work at once. Fields that need a restart say so.
- Each field shows where its value comes from. **Reset** returns to the value in the configuration file, which Pawn never changes.
- Passwords and tokens are shown only as set or not set.

## Look inside

The **Diagnostics** pages show what Pawn is doing:

- **Usage & analytics**: [models, tools and costs]({{< relref "analytics" >}})
- **Scheduler activity**: [what runs when]({{< relref "schedules" >}})
- **Storage & health**: database, files, disk space and warnings
- **Backups**: [the last good one and a button for a new one]({{< relref "backups" >}})
- **Browser extension**: versions and downloads
- **Configuration**: the settings in use, with secrets hidden

{{< shot name="storage-health" alt="Storage and health: a list of checks with green marks and the sizes below" >}}
