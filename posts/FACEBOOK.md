# Facebook cross-posts (Safwan's rule, 2 Dec 2026)
Everything posted on Instagram @safwanistaa (grid carousels, Marketing Class lessons, PUBLIC food Shorts) is also posted to BOTH Facebook Pages
via Windsor.ai connector "facebook_organic": Safwan.Jourmey (1249320974935057) and Safwan: The Marketing Mentor (666474569875216).
NOT cross-posted: Instagram Trial Reels, Instagram stories.
Shorts -> action create_reel {video_url, description}. Carousels/lessons -> create_multi_photo_post {message, photos:[{image_url}]}.
Facebook API limit: max 30 posts per Page per day.
Backfill: the public Shorts posted on Instagram before 2 Dec 2026 are cross-posted 2 per Shorts run (oldest first), any public Short in shorts/LOG.csv with an ig_reel_id whose file is not yet listed below.

Format: - <Dubai date> | <type: short/carousel/lesson> | <source: shorts file or posts folder> | IG <ig media id> | FB-Jourmey <post id> | FB-Mentor <post id>

- 2026-12-02 | short | shorts/v07/v07_p4.mp4 | IG 18349649212262119 | FB-Jourmey 1249320974935057_122126000001452419 | FB-Mentor 666474569875216_122194855400854255
- 2026-12-02 | carousel | posts/2026-12-02-morning-dune-audition | IG 18162726046504483 | FB-Jourmey 1249320974935057_122126001003452419 | FB-Mentor 666474569875216_122194855970854255
- 2026-12-02 | short | shorts/v07/v07_p5.mp4 | IG 18426841339153804 | FB-Jourmey 1249320974935057_122126074467452419 | FB-Mentor 666474569875216_122194892648854255
- 2026-12-02 | short | shorts/v01/v01_p1.mp4 | IG 18117526313099849 | FB-Jourmey 1249320974935057_122126074647452419 | FB-Mentor 666474569875216_122194892810854255
- 2026-12-02 | short | shorts/v02/v02_p1.mp4 | IG 18473193790191165 | FB-Jourmey 1249320974935057_122126074863452419 | FB-Mentor 666474569875216_122194892990854255
- 2026-12-03 | short | shorts/v07/v07_p6.mp4 | IG 18133434109691329 | FB-Jourmey 1249320974935057_122126160645452419 | FB-Mentor 666474569875216_122194943600854255
- 2026-12-03 | short | shorts/v01/v01_p2.mp4 | IG 18202193530384652 | FB-Jourmey 1249320974935057_122126160723452419 | FB-Mentor 666474569875216_122194943888854255
- 2026-12-03 | short | shorts/v01/v01_p3.mp4 | IG 17913085326666195 | FB-Jourmey 1249320974935057_122126160843452419 | FB-Mentor 666474569875216_122194943966854255
- 2026-12-03 | short | shorts/v09/v09_p1.mp4 | IG 17961575157266953 | FB-Jourmey 1249320974935057_122126200713452419 | FB-Mentor 666474569875216_122194967414854255
- 2026-12-03 | short | shorts/v01/v01_p4.mp4 | IG 17993167545085917 | FB-Jourmey 1249320974935057_122126200857452419 | FB-Mentor 666474569875216_122194967780854255
- 2026-12-03 | short | shorts/v01/v01_p5.mp4 | IG 18104466650342301 | FB-Jourmey 1249320974935057_122126201115452419 | FB-Mentor 666474569875216_122194967978854255
- 2026-12-03 | short | shorts/v09/v09_p2.mp4 | IG 17908236198672525 | FB-Jourmey 1249320974935057_122126236677452419 | FB-Mentor 666474569875216_122194985174854255
- 2026-12-03 | short | shorts/v01/v01_p6.mp4 | IG 18122558492004332 | FB-Jourmey 1249320974935057_122126236881452419 | FB-Mentor 666474569875216_122194985258854255
- 2026-12-03 | short | shorts/v03/v03_p1.mp4 | IG 18030473870861998 | FB-Jourmey 1249320974935057_122126237223452419 | FB-Mentor 666474569875216_122194985348854255
