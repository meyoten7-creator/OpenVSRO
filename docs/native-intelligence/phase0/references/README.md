# Reference register · 27 December 2026 UTC

**Partial research, no external code or assets adopted.** This is evidence of what was reviewed, not evidence that any product works with this tree. The linked OpenVSRO source and its native services remain authoritative. No external project was built or run. No adapter, proxy, replacement client, new asset writer or management host was introduced.

## What was checked

[Repository snapshots](repositories.csv) records eight GitHub default branches, exact commits and dates, blob counts from non-truncated recursive trees, and available README/license hashes. [Selected files](selected-files.csv) pins 14 full source or documentation downloads by URL and SHA-256. Review was selective. A missing root license is **not** permission. AGPL projects and their dependencies would need a separate compatibility decision; even MIT projects need a provenance and notice review before reuse. These are comparison points for independent native work only.

| Pinned tree | Observation | Application and limit |
|---|---|---|
| Edynu/Silkroad-Reimagined `0caa0d1abd02` | `World.cpp:101–108` interest grid; `Monsters.cpp:32–54` distance/reach; `NavPath.cpp:58` terrain/bridge handling; `Combat.cpp:158–160` scaling inputs. Different server protocol and storage design. | Compare interest, distance, collision and grouping tests with GS world layers and shared NavMesh. Not a 1.188 wire, damage, ownership or database implementation. |
| halillcam/ProjectNatanz `1e84486fad0a` | Smart targeting options separate mode and range; third-party notice file present. | Consider bounded targeting policy, not client automation. Check server eligibility, reachability and budget at decision time. |
| Silkroad-Developer-Community/OasisBot `e0c3aa693b92` | `NavigationManager.cs:309` queue, `TargetBundle.cs:44–65` temporary exclusions. The small NavMesh API wrapper alone does not establish navigation semantics. | Test unreachable-target expiry, path costs, failure/backoff and reassessment against actual server navigation. Multiple advertised client versions are not interchangeable. |
| JellyBitz/vSRO-ServerAddon `5474aa69f0d9` | Archived. The README names 19 different actions. Inventory addition is not a nearby world drop. | Only the concepts in the [19 mappings](../features/actions.csv); numeric ordinals are not transport contracts. No legacy execution mechanism. |
| DummkopfOfHachtenduden/SilkroadDoc `8473d441e69d` | Archived README names 1.188. | A version lead only, not in-game verification. |
| ferdoran/silkroad-docs `01969be5d2d7` | Read the spawn, GM request and B010 documents. The latter's character-select label conflicts with the in-game GM reply in this checkout. | Compare connection, direction and state first. [Native command path](../GM.md) and the distinct [SMC path](../../22-SMC-INTEGRATION-MATRIX.md) take precedence. |
| JellyBitz/srodevs-docs `64c96974f778` | DDJ and map documents describe 12-byte signatures. | Compare with native loader behavior; this does not prove an asset exists or is loadable. |
| JellyBitz/File2Pk2 `5d9863e4ab4c` | Import utility; root license not observed. | No execution, write, import or compatibility claim. See [staging and read-back gates](../RESOURCES.md). |

## Public feature claims

[Claims register](claims.csv) records the exact consulted URLs, HTTP result, UTC, digest for retrieved pages, claim type, date/build where observed, explicit version support, licensing model and candidate IDs. Line references in review notes refer to the observed plain-text snapshots, not stable vendor anchors. Of 21 entries, 10 returned pages, nine returned 403 and two were deliberately excluded (an untrusted repost and an unrelated version). **403 means unknown**, not absent or discontinued. No attempts to get around access controls.

* The NycterMoon listing advertises progression, autonomous roles, offline activity, an alt manager, taxi and mercenaries on a different implementation. Verify real persistence, exclusivity, restart and client-off behavior independently. Do not claim equivalent gameplay or population capacity.
* VSROPlus and KGuardEDGE pages suggest reverse/party behavior, linking, rankings and Media dependencies. A vendor reference to triggers or a pack does not justify adding either. The vSroMax listing explicitly advertises 1.188 and rental terms; this is seller testimony, not tested compatibility.
* F8Filter, TGuard, the WFilter release and a community index provide historical, sales or announcement evidence only. A reference to free source is not license verification. The remaining technical catalogs, actual builds and active status are unresolved. No cracked material was obtained.

**Next:** resolve each proposed behavior separately against the [impact records](../features/README.md), with a dated source, version, rights check, actual native call and visible acceptance case. Pending: comprehensive vendor-by-feature reconciliation, full architecture review of applicable sources, and real target-client and asset verification. Parts 3–9 are not signed off.
