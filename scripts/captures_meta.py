"""Metadata for postings captured from official pages. One entry per listing_id."""
GH = "https://job-boards.greenhouse.io/anthropic/jobs/"
WB = "https://web.archive.org/web/"
CAPTURES = {
 "L009": dict(job_id="5391983008", url=GH+"5391983008", archive=WB+"20261125082945/"+GH+"5391983008", sha="c2cd522699074ac1a6983ac54d565434649082931e1ac7fc84b2b696f61110a1"),
 "L012": dict(job_id="5454315008", url=GH+"5454315008", archive=WB+"20261125134251/"+GH+"5454315008", sha="51373ef8b1c14c8f087891e922efedd1adf6354c8b12379eae49a754b93b5f5f"),
 "L013": dict(job_id="5454535008", url=GH+"5454535008", archive=WB+"20261019044759/"+GH+"5454535008", sha="ae7f7164781c7c1d2847dc927690074ba019d6b4e578831494de7947bc32e544"),
 "L014": dict(job_id="5452691008", url=GH+"5452691008", archive=WB+"20261026125731/"+GH+"5452691008", sha="72347dd0ba3acf33c03262997fea2295245b68ee170c1767110b1219eddc6413"),
 "L015": dict(job_id="5498412008", url=GH+"5498412008", archive=WB+"20261202032751/"+GH+"5498412008", sha="90ce961d7ca4d97d2c25d66daf799426215e70b789341e2d3fc082924593a8e0"),
 "L020": dict(job_id="5486907008", url=GH+"5486907008", archive=WB+"20261204175303/"+GH+"5486907008", sha="a53217ca82a6d7f4f6369c36141600b8e3acf4e9e0f4aa090141554b52c4f162"),
 "L021": dict(job_id="5493884008", url=GH+"5493884008", archive=WB+"20261204175334/"+GH+"5493884008", sha="9f32a450ad805e64f5c686a41227398b76dd397ad610113b293dad5e1d190c8e"),
}
MC = "https://www.metacareers.com/profile/job_details/"
def _m(jid, ts, sha): return dict(job_id=jid, url=MC+jid, archive=WB+ts+"/"+MC+jid+"/", sha=sha)
CAPTURES.update({
 "L002": _m("1544779060820466","20261204180529","021cc87c922aca3625ad5962fbbfb30f24cb474d639764481fb630b42aa989af"),
 "L003": _m("1421379753477566","20261204180535","4876c6f454a48b8618ba7bf67cfb1bada8714f775154121f406aaade0e365ac2"),
 "L004": _m("1092820423611310","20261204180540","af6fae2cf1fe87c1cc5a8d7651f4515716f8a91d5cdc89222ea0e6322d4c45a8"),
 "L005": _m("2877522235965538","20261204180618","072cc1d064c8e964e949adba7125f6e345aba4ff84f68cbed03037eb00114d14"),
 "L033": _m("1742298494281593","20261204180625","845bead948994a6884b660eb4f4a07cebac5042fae093f382b5aae41f1f730c8"),
 "L034": _m("1085220291045487","20261204180633","a55ed87329f55fe95c7be7422c83158b781ad4fb00994c0171ab7adab9b55d23"),
})
CAPTURE_DATE = "2026-12-04"

# v0.6 captures (Amazon, Google). Checksums here are of the text with one line per paragraph, joined by newlines
# (norm="lines"); the earlier captures use all whitespace collapsed to single spaces.
CAPTURES_V06 = {
 "L017": dict(company="Amazon", job_id="10541572", url="https://amazon.jobs/en/jobs/10541572/community-engagement-manager-aws-incommunities", archive="https://web.archive.org/web/20261204201010/https://amazon.jobs/en/jobs/10541572/community-engagement-manager-aws-incommunities", sha="ca9e2cbe6c793520fef237a3d448586c867f17f3863ee8c5c7673b5aa8fe3403", norm="lines"),
 "L018": dict(company="Google", job_id="89182713449194182", url="https://www.google.com/about/careers/applications/jobs/results/89182713449194182", archive="https://web.archive.org/web/20261204201128/https://www.google.com/about/careers/applications/jobs/results/89182713449194182", sha="5b71ab53536b7b555dbaf241da2149e82ad481240aa477fa1fe2d7057fa28296", norm="lines"),
 "L029": dict(company="Google", job_id="92124068114768582", url="https://www.google.com/about/careers/applications/jobs/results/92124068114768582", archive="https://web.archive.org/web/20261204201205/https://www.google.com/about/careers/applications/jobs/results/92124068114768582", sha="e192c6952d79f7360d3bd4f3206dea733fe0eb790c4d5c48430addd5c549d8d2", norm="lines"),
 "L035": dict(company="Amazon", job_id="10486816", url="https://www.amazon.jobs/en/jobs/10486816/senior-manager-community-engagement-aws-incommunities", archive="https://web.archive.org/web/20261204200901/https://www.amazon.jobs/en/jobs/10486816/senior-manager-community-engagement-aws-incommunities", sha="f0b88974930dd2b6a8695e932bc93c9b7f606a11e90d796fe44c10c2d3e49007", norm="lines"),
 "L037": dict(company="Amazon", job_id="10609387", url="https://amazon.jobs/en/jobs/10609387/community-engagement-manager-incommunities-aws", archive="https://web.archive.org/web/20261204200933/https://amazon.jobs/en/jobs/10609387/community-engagement-manager-incommunities-aws", sha="a9e22d46b2bb3e923dacc1a756bd7c4222dc5dc10dd0344658787d90ff80fd22", norm="lines"),
 "L039": dict(company="Amazon", job_id="10596936", url="https://www.amazon.jobs/en/jobs/10596936/senior-energy-and-water-public-affairs-manager-aws-west-energy-and-water-team", archive="https://web.archive.org/web/20261204200907/https://www.amazon.jobs/en/jobs/10596936/senior-energy-and-water-public-affairs-manager-aws-west-energy-and-water-team", sha="a34b3cafc4650cc06c10a0f16abf47ef2382f545eb63e38eeb1b8c175e07608f", norm="lines"),
 "L042": dict(company="Amazon", job_id="10541573", url="https://www.amazon.jobs/en/jobs/10541573/community-engagement-manager-aws-incommunities-aws-incommunities", archive="https://web.archive.org/web/20261204200857/https://www.amazon.jobs/en/jobs/10541573/community-engagement-manager-aws-incommunities-aws-incommunities", sha="e5d15193126008f55ae3ba8f39bd655d32de91cbb8f1965221e89bcd18420bf9", norm="lines"),
 "L043": dict(company="Google", job_id="115782257662141126", url="https://www.google.com/about/careers/applications/jobs/results/115782257662141126-community-development-manager-google-data-centers", archive="https://web.archive.org/web/20261204200940/https://www.google.com/about/careers/applications/jobs/results/115782257662141126-community-development-manager-google-data-centers", sha="46a801833a4ad8ff0972ed48e94acb3174d6470cb7f2a4f3e6b767c7341e233b", norm="lines"),
 "L044": dict(company="Google", job_id="126402032452936390", url="https://www.google.com/about/careers/applications/jobs/results/126402032452936390", archive="https://web.archive.org/web/20261204201239/https://www.google.com/about/careers/applications/jobs/results/126402032452936390", sha="7efd09aec419fd2e7cb6fbe44e89f27b13987f009041ca52b7a824ecceca6522", norm="lines"),
 "L045": dict(company="Google", job_id="75501855336997574", url="https://www.google.com/about/careers/applications/jobs/results/75501855336997574", archive="https://web.archive.org/web/20261204201309/https://www.google.com/about/careers/applications/jobs/results/75501855336997574", sha="ccacfe1b180b8218bb7d91044f1df5af5bfcc3469facabca6171f412fa516067", norm="lines"),
}

# v0.7 captures (Microsoft, Oracle, OpenAI, one more each for Amazon and Anthropic). Same checksum rule as v0.6 (norm="lines").
CAPTURES_V07 = {
 "L016": dict(company="OpenAI", job_id="b5a6e300-5f33-4ac8-9fb3-11578e5cdd14", url="https://jobs.ashbyhq.com/openai/b5a6e300-5f33-4ac8-9fb3-11578e5cdd14", archive="https://web.archive.org/web/20261204202905/https://jobs.ashbyhq.com/openai/b5a6e300-5f33-4ac8-9fb3-11578e5cdd14", sha="af71b8b62b2873e68b96e0360d03e9d865467960a5a0199e4333e3b1eb1d5ec0", norm="lines"),
 "L024": dict(company="Microsoft", job_id="200068108", url="https://apply.careers.microsoft.com/careers/job/1970393557076006", archive="https://web.archive.org/web/20261204202850/https://apply.careers.microsoft.com/careers/job/1970393557076006", sha="3078dba92d5816fe08d816f0548025a2d7c82a719eb5a93dfa5ec1d8deb72cf2", norm="lines"),
 "L028": dict(company="Oracle", job_id="340824", url="https://careers.oracle.com/en/sites/jobsearch/job/340824", archive="https://web.archive.org/web/20261204203052/https://careers.oracle.com/en/sites/jobsearch/job/340824", sha="df9cd2102ee5d0b17880c4498adea6e56b6f66e5baa6aaf9072c569242799e86", norm="lines"),
 "L040": dict(company="Microsoft", job_id="200059362", url="https://apply.careers.microsoft.com/careers/job/1970393557022516", archive="https://web.archive.org/web/20261204202929/https://apply.careers.microsoft.com/careers/job/1970393557022516", sha="a962bbfe43101b609a0fa1988aab4d77bd87a6a9b9c5de3599d56d5349a99ef5", norm="lines"),
 "L046": dict(company="Amazon", job_id="10573908", url="https://www.amazon.jobs/en/jobs/10573908/senior-energy-and-water-public-affairs-manager-aws-east-energy-and-water-team", archive="https://web.archive.org/web/20261204203153/https://www.amazon.jobs/en/jobs/10573908/senior-energy-and-water-public-affairs-manager-aws-east-energy-and-water-team", sha="f74b44af1693331c69168ba3e947cbe36aabe9c6241474a22e9ee7a25e30d660", norm="lines"),
 "L047": dict(company="Microsoft", job_id="200059364", url="https://apply.careers.microsoft.com/careers/job/1970393557022509", archive="https://web.archive.org/web/20261204202937/https://apply.careers.microsoft.com/careers/job/1970393557022509", sha="5f4ac7a5ea6f5955ebebc6919199dc38193f36e03bcc3961b3414294ec7b5733", norm="lines"),
 "L048": dict(company="Microsoft", job_id="200068109", url="https://apply.careers.microsoft.com/careers/job/1970393557076007", archive="https://web.archive.org/web/20261204203201/https://apply.careers.microsoft.com/careers/job/1970393557076007", sha="7da0e33ce360bf87ff3357d80371432febd5e89bd3c01627eb8fbf97da4eae32", norm="lines"),
 "L049": dict(company="Microsoft", job_id="200068750", url="https://apply.careers.microsoft.com/careers/job/1970393557079457", archive="https://web.archive.org/web/20261204203010/https://apply.careers.microsoft.com/careers/job/1970393557079457", sha="24473d8c65263758a927e7fbb14ded77cf60ff12985d95646f337166f67a40b4", norm="lines"),
 "L050": dict(company="Microsoft", job_id="200068741", url="https://apply.careers.microsoft.com/careers/job/1970393557079456", archive="https://web.archive.org/web/20261204203017/https://apply.careers.microsoft.com/careers/job/1970393557079456", sha="c9d973b9501007bda8a164a77341fe926088a6a7a562272a15c09dea7d657faa", norm="lines"),
 "L052": dict(company="Anthropic", job_id="5456315008", url="https://job-boards.greenhouse.io/anthropic/jobs/5456315008", archive="https://web.archive.org/web/20261204202919/https://job-boards.greenhouse.io/anthropic/jobs/5456315008", sha="2d86fd1a03430370123f8df050488e2cba5dccd4e8927ae0373a86129035642a", norm="lines"),
 "L053": dict(company="OpenAI", job_id="ecb1119c-0439-4b8d-938b-851b3ed84a02", url="https://jobs.ashbyhq.com/openai/ecb1119c-0439-4b8d-938b-851b3ed84a02", archive="https://web.archive.org/web/20261204202838/https://jobs.ashbyhq.com/openai/ecb1119c-0439-4b8d-938b-851b3ed84a02", sha="0bf90e34911dbd993dcfd702dffa693e1579a1f7f05fed2760bfc05cec0dc964", norm="lines"),
}
