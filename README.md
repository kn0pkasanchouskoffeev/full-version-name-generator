# Full Version Name Generator
A simple program which converts a short name of a Minecraft version to a full one.

<br> Short version names exist to make them more compact and also to disambiguate them if multiple ones were released with the same label.
<br> There is one problem with them, however, and that is there is no agreed way to decrypt most of them, which might make them confusing for some readers, or just ugly, like "Beta 1.9 Pre-Release 3-1".
<br> It's also just fun to think about how these compact strings of characters may be interpreted as something meaningful.
<br> This program converts a short version name to a full one. It can convert one at a time or from a file.
<br> For the purposes of this documentation, single quotes (') will be used when talking about short version names, and double quotes (") - when talking about full version names.

## Structure
Every short version name should follow the same structure, consisting of the phase, base number and optional additional tags separated by dashes:

<br> *(phase)(base number)-(tag 1)-(tag 2)-...*

<br> Example: 'a1.0.14-1659-launcher'
<br> Here 'a' is the phase (Alpha), '1.0.14' is the base number, '1659' is the first tag (which refers to the time the version was released, 16:59), and 'launcher' is the second tag, which states that this is the version used in the official Minecraft launcher, which may be different from the original.

### Phases
Phase is the beginning of the version string, it will be placed in an expanded form at the beginning of the full version string as well.
<br> 'pc' - "Pre-Classic"
<br> 'rd' - "Rubydung" (sometimes used to refer to some Pre-Classic versions)
<br> 'mc' - "Minecraft" (sometimes used to refer to unlabeled Classic builds before 0.0.2a)
<br> 'c' - "Classic"
<br> '4k' - "4k"
<br> 'in' - "Indev"
<br> 'inf' - "Infdev"
<br> 'a' - "Alpha"
<br> 'b' - "Beta"
<br> 'af' - "April Fools"
<br> 'combat' or 'ct' - used to refer to the experimental combat test versions released in 2019-2020. Automatically sets the phase to "Experiment" and base number to "Combat Test" + whatever comes next.
<br> If no phase is specified, the program will set the phase "Release", unless the string contains the letter W or some other tag overrides it, which will set it to "Snapshot".
<br> There is also an "Experiment" phase which can only be set using tags or if it is a combat test version.

### Base numbers
Base number comes immediately after phase with no dash. In most cases, the program will left the base number the same in the full name, besides a few exceptions:
<br> If the phase is "Classic" and the string contsins 'st', then it is a survival test version. 'st' will be replaced with "Survival Test" and the neighboring symbols (notably, underscores) will be replaced with spaces. e.g. 'c0.24_st_03' -> "Classic 0.24 Survival Test 03".
<br> If the phase is "Alpha", the program will add a "v" at the beginning of the base number.
<br> To properly display the name of the 2019 April Fools' version 3D Shareware v1.34, the program will automatically correct the formating for 'af3Dshareware1.34'.
<br> Any infinity (∞) symbols will be replaced with "infinite" to better name the 2020 April Fools' version 20w14∞.

### Tags
There can be any number of tags in the name and they need to be separated by a dash (-). All of the tags will be replaced by something else in a full name, separated by spaces.
#### Trivial
Trivial tags require the tag string to match them fully. Some of them will override the phase.
##### Do not override the phase
'launcher' - "(launcher version)"
<br> 'renew' - "(renewed signature)"
<br> 'c' - "(creative)"
<br> 's' - "(survival)"
<br> 'pcgamer' - "PC Gamer demo"
##### Override the phase to "Snapshot" if it was "Release" before
'trailer' - "(trailer showcase)"
<br> 'tominecon' - "(Minecon showcase)"
<br> 'preview' - "Preview"
<br> 'wip' - "Work in Progress"
<br> 'pre' - doesn't add anything to the full name but overrides the phase
##### Override the phase to "Experiment" if it was "Release" or "Snapshot" before
'unobf' - "Unobfuscated"
#### Numbers
Number tags are used to disambiguate versions released with the same label. The specific way is determined by the number of digits.
<br> 1 digit '*N*' - by revision number - "(revision *N*)"
<br> 4 digits '*HHMM*' - by time - "(at *HH*:*MM*)"
<br> 6 digits '*DDHHMM*' - by the day of a month and time - "(from the *DD*th at *HH*:*MM*)"
<br> 8 digits '*YYYYMMDD*' - by date - "(from [month name by *MM*] *DD*th, *YYYY*)"
<br> Numbers with a different number of digits than these or with invalid months will be ignored.
#### Mixed
Mixed tags are those which include a string followed by a number, such as 'rc1' or 'dev5'. If there is no number after the string, it will instead display as an unknown tag.
<br> All of these tags will override the "Release" phase to "Snapshot" (except 'exp' and 'es' which will do "Experiment" instead)
<br> 'snap*X*' - "Snapshot *X*"
<br> 'pre*X*' - "Pre-Release *X*"
<br> 'rc*X*' - "Release Candidate *X*"
<br> 'dev*X*' - "Developer Build *X*"
<br> 'tb*X*' - "Test Build *X*"
<br> 'b*X*' - "Beta *X*"
<br> 'exp*X*' or 'es*X*' - "Experimental Snapshot *X*"
#### Unknown
Unknown tags will be displayed as "("*tag*" version)"

## Which short numbers will not work!
<br> Blank ones.
<br> If you write snapshots, pre-releases and release candidates like they are written in the launcher (such as '26.3-snapshot-7' or '26.2-pre-1').
<br> If you write Beta 1.6 Test Build 3 like 'b1.6_test_build_3'.
<br> If you write Beta 1.3 PC Gamer Demo as 'b1.3-pcgamer_demo'.
<br> If the date/time disambiguation tags contain letters (notably, Omniarchive index has some with letters X).
<br> If you use specific Omniarchive's tags ('13w04a-whitelinefix').
<br> If you use some of nasko222's names for remakes (like 'b1.9-pre2-b-2-230911' or 'in-20100113c').
<br> If you don't add 1 after 'dev' for the first developer build of a version or after 'pre' for the first pre-release.
