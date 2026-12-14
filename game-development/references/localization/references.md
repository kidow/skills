# Evidence and limits

Use these sources for decisions they actually address. Recheck engine and service behavior against the selected version.

## Production accounts

- [IGDA guidance](https://igda-website.s3.us-east-2.amazonaws.com/wp-content/uploads/2021/04/09142137/Best-Practices-for-Game-Localization-v22.pdf) and [Active Gaming Media](https://www.activegamingmedia.com/index.php/en/ent-localization-en/game-translation-localization/) describe preparation, reference material and review. Adapt the workflow to team size. A vendor description does not establish savings.
- [Capcom interview](https://news.capcomusa.com/2022/08/22/interview-with-capcoms-localization-team/) illustrates collaboration on terminology, UI constraints and character voice.
- [Papers, Please implementation](https://dukope.com/devlogs/papers-please/localizing-1/) and [player testing](https://dukope.com/devlogs/papers-please/localizing-2/) connect context IDs with real audience feedback. A renamed country was reverted after testing changed the team's understanding of its perceived tone.
- [Ys VIII localization issues](https://www.gamespot.com/articles/publisher-apologizes-for-bad-localization-in-ys-vi/1100-6453953/) and [subsequent revision](https://www.gematsu.com/2018/01/ys-viii-relocalization-update-now-available) illustrate rework across terminology, graphics and recorded dialogue. They do not establish an AI cause.

## Research

- [Literary paragraph translation](https://aclanthology.org/2023.wmt-1.41/) found benefits from larger units but remaining omissions. [Document translation research](https://aclanthology.org/2025.mtsummit-1.10/) cautions that pronoun handling may still fail.
- [Korean-to-English discourse tests](https://aclanthology.org/2025.coling-main.110/) motivate checks for omitted referents. Do not generalize the result to the reverse direction.
- [Black Myth: Wukong case study](https://aclanthology.org/2025.lm4dh-1.16/) examines cultural nuance in Chinese-to-English localization. [Game text evaluation research](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003319988) motivates assessment by player task.
- [Game LQA benchmark](https://aclanthology.org/2026.amta-research.12/) evaluates detection of seeded defects. F1 is neither translation accuracy nor evidence of spoiler preservation. [Judge order bias](https://aclanthology.org/2025.ijcnlp-long.18/) motivates blind comparison. Test each project's actual content before choosing a model.
