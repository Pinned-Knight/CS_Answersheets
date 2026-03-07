|     |     | Pix2Struct: |        | Screenshot |          | Parsing       | as  | Pretraining |     | for |     |     |     |
| --- | --- | ----------- | ------ | ---------- | -------- | ------------- | --- | ----------- | --- | --- | --- | --- | --- |
|     |     |             | Visual |            | Language | Understanding |     |             |     |     |     |     |     |
KentonLee*1 MandarJoshi*1 IuliaTurc2 HexiangHu1 FangyuLiu3 JulianEisenschlos1
|     | UrvashiKhandelwal1 |          |     |     | PeterShaw1 | Ming-WeiChang1 |     | KristinaToutanova1 |     |     |     |     |     |
| --- | ------------------ | -------- | --- | --- | ---------- | -------------- | --- | ------------------ | --- | --- | --- | --- | --- |
|     |                    | Abstract |     |     |            | 1.Introduction |     |                    |     |     |     |     |     |
3202 nuJ 51  ]LC.sc[  2v74330.0122:viXra
|                   |      |           |      |             |     | Research                                | on            | the interaction |     | between | language     | and            | vision   |
| ----------------- | ---- | --------- | ---- | ----------- | --- | --------------------------------------- | ------------- | --------------- | --- | ------- | ------------ | -------------- | -------- |
|                   |      |           |      |             |     | has                                     | traditionally | focused         | on  | tasks   | where images |                | and text |
| Visually-situated |      | language  | is   | ubiquitous— |     |                                         |               |                 |     |         |              |                |          |
|                   |      |           |      |             |     | canbeseparatedintodistinctchannels,e.g. |               |                 |     |         |              | visualquestion |          |
| sources range     | from | textbooks | with | diagrams    | to  |                                         |               |                 |     |         |              |                |          |
However,visually-situated
answeringorimagecaptioning.
| web pages | with | images | and tables, |     | to mobile |     |     |     |     |     |     |     |     |
| --------- | ---- | ------ | ----------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
languageisafarmorepervasivewayinwhichthesemodal-
| apps with       | buttons      | and forms. |     | Perhaps   | due to |                                |     |     |     |     |                       |     |     |
| --------------- | ------------ | ---------- | --- | --------- | ------ | ------------------------------ | --- | --- | --- | --- | --------------------- | --- | --- |
|                 |              |            |     |           |        | itiesinteractandblendtogether. |     |     |     |     | Forexample,documents, |     |     |
| this diversity, | previouswork |            | has | typically | relied |                                |     |     |     |     |                       |     |     |
tables,infographics,anduserinterfaces(UIs)areintended
| on domain-specific |               | recipes    | with  | limited        | sharing |                                         |               |               |         |             |          |            |          |
| ------------------ | ------------- | ---------- | ----- | -------------- | ------- | --------------------------------------- | ------------- | ------------- | ------- | ----------- | -------- | ---------- | -------- |
|                    |               |            |       |                |         | to be                                   | consumed      | holistically, |         | without     | clear    | boundaries | be-      |
| of the underlying  |               | data,      | model | architectures, |         |                                         |               |               |         |             |          |            |          |
|                    |               |            |       |                |         | tweentextualandvisualelements(Figure1). |               |               |         |             |          | Comprehen- |          |
| and objectives.    |               | We present |       | Pix2Struct,    |         |                                         |               |               |         |             |          |            |          |
|                    |               |            |       |                |         | sive                                    | understanding |               | of this | information | requires | a          | deep set |
| a pretrained       | image-to-text |            | model | for            | purely  |                                         |               |               |         |             |          |            |          |
ofskills,includingtheabilitytorecognizetext,understand
| visual language |     | understanding, |     | which | can be |     |     |     |     |     |     |     |     |
| --------------- | --- | -------------- | --- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
language,andincorporatediversevisualcontext.
| finetuned | on tasks | containing |     | visually-situated |     |     |     |     |     |     |     |     |     |
| --------- | -------- | ---------- | --- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
language. Pix2Struct is pretrained by Previousworkonunderstandingvisually-situatedlanguage
learning to parse masked screenshots of web isscattered.Thefocusistypicallyoncomplextask-specific
pages into simplified HTML. The web, with its combinations of available inputs and tools. For example,
|          |           |          |         |           |     | document-understanding |     |     | models |     | (Huang et | al., 2022) | rely |
| -------- | --------- | -------- | ------- | --------- | --- | ---------------------- | --- | --- | ------ | --- | --------- | ---------- | ---- |
| richness | of visual | elements | cleanly | reflected | in  |                        |     |     |        |     |           |            |      |
the HTML structure, provides a large source on external OCR systems, UI-understanding models rely
of pretraining data well suited to the diversity on platform-specific metadata (e.g. Android view hierar-
of downstream tasks. Intuitively, this objective chy)(Baietal.,2021),anddiagram-understandingmodels
subsumes common pretraining signals such as rely on diagram parses (Kembhavi et al., 2016). Domain-
OCR,languagemodeling,andimagecaptioning. specificengineeringcanbeeffectiveforhigh-resourceset-
In addition to the novel pretraining strategy, tings such as documents, where there is an abundance of
we introduce a variable-resolution input rep- toolsanddataavailable. However,thesepipelinedmodels
resentation and a more flexible integration of lack sharing of the underlying data, model architectures,
language and vision inputs, where language andobjectivesacrossdomains,limitingtheirgeneralappli-
prompts such as questions are rendered directly cability. Moreover, relying on external systems like OCR
ontopoftheinputimage. Forthefirsttime,we increases engineering complexity, limits adaptability, and
show that asingle pretrained model can achieve can increase overall computational cost. Recent work on
|                  |     |            |         |     |            | OCR-free, | end-to-end |     | document |     | understanding | from | im- |
| ---------------- | --- | ---------- | ------- | --- | ---------- | --------- | ---------- | --- | -------- | --- | ------------- | ---- | --- |
| state-of-the-art |     | results in | six out | of  | nine tasks |           |            |     |          |     |               |      |     |
across four domains: documents, illustrations, ages (Kim et al., 2022; Davis et al., 2022) has attempted
userinterfaces,andnaturalimages. to remove such task-specific engineering and reliance on
|        |     |         |     |     |                | external                          | components  |     | during | inference     | by               | learning    | to de- |
| ------ | --- | ------- | --- | --- | -------------- | --------------------------------- | ----------- | --- | ------ | ------------- | ---------------- | ----------- | ------ |
|        |     |         |     |     |                | code                              | OCR outputs |     | during | pretraining—a |                  | significant | step   |
|        |     |         |     |     |                | towardsmoregeneral-purposemodels. |             |     |        |               | However,thefocus |             |        |
| *Equal |     | 1Google |     |     | 2succinctly.ai |                                   |             |     |        |               |                  |             |        |
contribution Research on text at the surface level limits the depth of knowledge
3University
of Cambridge. Correspondence to: Ken- transferredfromunsuperviseddata.
| ton Lee <kentonl@google.com>, |     |     | Mandar |     | Joshi <man- |     |     |     |     |     |     |     |     |
| ----------------------------- | --- | --- | ------ | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
darj@google.com>. WepresentPix2Struct2, apretrainedmodelthatcom-
|     | 40th |     |     |     |     | 2For |     |     |     |     |     |     |     |
| --- | ---- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
Proceedings of the International Conference on Machine pretrained checkpoints and code, see https://
Learning,Honolulu,Hawaii,USA.PMLR202,2023. Copyright github.com/google-research/pix2struct.
2023bytheauthor(s).
1

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
|         | ScreenshotParsingPretraining |             |     |     |     |           |     | AI2D |         | Screen2Words |     |      | DocVQA  |     |
| ------- | ---------------------------- | ----------- | --- | --- | --- | --------- | --- | ---- | ------- | ------------ | --- | ---- | ------- | --- |
| <<Pro>  |                              |             |     |     |     | carnivore |     |      | list    | of videos    |     | Fred | LeCrone |     |
| <<<$15> | </mo>>                       |             |     |     |     |           |     |      | for     | weather      |     |      |         |     |
| <<20    | users                        | included>   |     |     |     |           |     |      | reports | in           |     |      |         |     |
| <10     | GB                           | of storage> |     |     |     |           |     |      |         |              |     |      |         |     |
different
| <Priority |     | email | support> |     |     |     |     |     |     |     |     |     |     |     |
| --------- | --- | ----- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
locations
| <Help | center     |     | access>> |     |     |     |     |     |     |     |     |     |     |     |
| ----- | ---------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <Get  | started>>> |     |          |     |     |     |     |     |     |     |     |     |     |     |
Figure 1: Examples of visually-situated language understanding tasks, including diagram QA (AI2D), app captioning
(Screen2Words),anddocumentQA(DocVQA).Wealsoincludeanexampleofourproposedpretrainingtask(screenshot
parsing)ontheleft.Pix2Structencodesthepixelsfromtheinputimage(above)anddecodestheoutputtext(below).
bines the simplicity of purely pixel-level inputs with the elswithdomain-specificpipelines,welagbehindthestate
generalityandscalabilityprovidedbyself-supervisedpre- oftheartinhigh-resourcedomainssuchasdocumentsand
trainingfromdiverseandabundantwebdata. Specifically, naturalimagesbutobservesignificantimprovements(rang-
|     |     | screenshot | parsing |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
we propose a objective that requires ing from 1 to 44 points) in low-resource domains such as
predicting an HTML-based parse from a masked screen- illustrationsandUIs. Wehopetheseresultsencouragethe
shot of a web page. HTML provides clean signals about community to continue developing such general-purpose
text,images,andlayouts,whilethemaskedinputsencour- methods and further enable new applications in this cur-
agejointreasoningabouttheirco-occurrence. Withthedi- rentlyfragmentedintersectionoflanguageandvision.
versityandcomplexityoftextualandvisualelementsfound
Tosummarize,ourmajorcontributionsareasfollows:
| on the web, | Pix2Struct |     | learns | rich | representations |     | of  |     |     |     |     |     |     |     |
| ----------- | ---------- | --- | ------ | ---- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
theunderlyingstructureofwebpages,whichweshowcan • We introduce the area of general-purpose visually-
effectively transfer to a variety of downstream visual lan- situatedlanguageunderstanding,whichconsistsofdi-
| guageunderstandingtasks. |     |     |     |     |     |     |     | versetasksbutcommonchallenges. |     |     |     |     |     |     |
| ------------------------ | --- | --- | --- | --- | --- | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- |
A key ingredient which enables this transfer is process- • Weproposeascreenshotparsingpretrainingobjective
ing inputs visually and holistically as they are intended basedontheHTMLsourceofwebpages. Ourobjec-
| for human | readers. | We  | introduce | variable-resolution |     |     | in- |     |     |     |     |     |     |     |
| --------- | -------- | --- | --------- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tiveisshowntobemoreeffectivethanpriorattempts
puts for vision transformers (ViT) that prevent distortion toenabletheelegantpixel-to-textdesignforgeneral-
| of the original |     | aspect ratio, | which | can | vary | greatly | across |     |     |     |     |     |     |     |
| --------------- | --- | ------------- | ----- | --- | ---- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- |
purposevisually-situatedlanguageunderstanding.
| documents,figures,andUIs. |     |     |     | Duringfinetuning,werender |     |     |     |     |     |     |     |     |     |     |
| ------------------------- | --- | --- | --- | ------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
other inputs (e.g., questions in VQA and bounding boxes • Weintroducevariable-resolutioninputrepresentations
inUItasks)ontotheimageinputforthetask. Ineffect,we toViTandnewfine-tuningstrategiesthatseamlessly
|     |     |     |     |     |     |     |     | integrate | language | and | vision | inputs | by directly | ren- |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | -------- | --- | ------ | ------ | ----------- | ---- |
consumeallourinputsthroughasinglemodality,simplify-
ingthemodalitycombinationprobleminpreviouswork. deringanytextpromptsontopoftheinputimage.
| We train | two | variants | with | 282M | and | 1.3B | pa- |     |     |     |     |     |     |     |
| -------- | --- | -------- | ---- | ---- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
2.Method
| rameters, | which | we  | refer | to as | Pix2Struct-Base |     |     |     |     |     |     |     |     |     |
| --------- | ----- | --- | ----- | ----- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Pix2Struct-Large
| and |     |     | respectively, |     | on  | 80M | screen- | 2.1.Background |     |     |     |     |     |     |
| --- | --- | --- | ------------- | --- | --- | --- | ------- | -------------- | --- | --- | --- | --- | --- | --- |
shotsofwebpagescollectedfromtheURLsintheC4cor-
pus (Raffel et al., 2020)3. Experiments on four domains Prior attempts at pixel-only modeling of visually situated
|     |     |     |     |     |     |     |     | language have | largely | focused | on  | documents | and | natural |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------- | ------- | --- | --------- | --- | ------- |
andninetasksshowthatourfinetunedmodelsstronglyout-
performDonut(rangingfrom9to53points),thestrongest images. For documents, Donut (Kim et al., 2022) and
existing baseline without pipelines. Compared with mod- Dessurt(Davisetal.,2022)combinepretrainedobjectives
|     |     |     |     |     |     |     |     | based on surface-level |     | features | from | synthetic | images | or  |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | -------- | ---- | --------- | ------ | --- |
3WedonotusethereleasedtextinC4.Thewebpagecontent
|     |     |     |     |     |     |     |     | predictedOCRoutputs. |     | Fornaturalimages,recentwork— |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | ---------------------------- | --- | --- | --- | --- |
andscreenshotswerecrawleddirectlyfromtheURLs.
GIT2(Wangetal.,2022a)andPaLI(Chenetal.,2022c)—
2

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Figure2:Comparisonofourvariableresolutioninputsandthetypicalfixedresolutioninput.Weillustratethepreprocessing
foratargetsequencelengthof36patchesforbothinputs.
focusesoncollectingandtrainingonlargescaleimagecap- but impactful change to the input representation to
tioningdatathattransferswelltodatasetswithnaturalim- make Pix2Struct more robust to various forms of
ages(e.g. TextCaps). visually-situated language. Before extracting fixed-size
patches,thestandardViTscalestheinputimagestoapre-
| We aim to                                  | provide | a single | pretrained |     | model | that can be |         |             |       |         |     |             |          |
| ------------------------------------------ | ------- | -------- | ---------- | --- | ----- | ----------- | ------- | ----------- | ----- | ------- | --- | ----------- | -------- |
|                                            |         |          |            |     |       |             | defined | resolution, | which | creates | two | undesirable | effects: |
| finetunedonawidervarietyoftasksanddomains. |         |          |            |     |       | Thein-      |         |             |       |         |     |             |          |
(1)rescalingtheimagedistortsthetrueaspectratio,which
puttoourmodelisanimageintheformofrawpixelsonly,
canbehighlyvariablefordocuments,mobileUIs,andfig-
andtheoutputistextintheformoftokensequences,sim-
|                |     |      |             |        |     |             | ures. (2) | transferring |     | these models |     | to downstream | tasks |
| -------------- | --- | ---- | ----------- | ------ | --- | ----------- | --------- | ------------ | --- | ------------ | --- | ------------- | ----- |
| ilar to Donut. | The | goal | is a visual | analog | of  | models like |           |              |     |              |     |               |       |
withhigherresolutionisnon-trivial(Touvronetal.,2019;
T5(Raffeletal.,2020),wherethegeneralityofsimplein-
Wangetal.,2021b),sincethemodelonlyobservesonespe-
putsandoutputsiscombinedwiththepowerofpretraining
cificresolutionduringpretraining.
| on large unsupervised |     |     | sources of | data. | During | finetuning, |     |     |     |     |     |     |     |
| --------------------- | --- | --- | ---------- | ----- | ------ | ----------- | --- | --- | --- | --- | --- | --- | --- |
thecomplexityofadaptingtodiversedownstreamtasksre- Weinsteadproposetoalwaysscaleourinputimageupor
sidesonlyindatapreprocessing. down such that we extract the maximal number of fixed-
sizepatchesthatfitwithinthegivensequencelength(Fig-
| Even without | visual | context, | pixel-only |     | language | model- |     |     |     |     |     |     |     |
| ------------ | ------ | -------- | ---------- | --- | -------- | ------ | --- | --- | --- | --- | --- | --- | --- |
ure2).Inorderforthemodeltohandlevariableresolutions
| ing for text  | has    | only recently | been        | attempted |           | (Rust et al., |                               |     |        |               |                      |          |            |
| ------------- | ------ | ------------- | ----------- | --------- | --------- | ------------- | ----------------------------- | --- | ------ | ------------- | -------------------- | -------- | ---------- |
|               |        |               |             |           |           |               | unambiguously,                |     | we use | 2-dimensional |                      | absolute | positional |
| 2022)—perhaps |        | because       | it requires | solving   | multiple  | hard          |                               |     |        |               |                      |          |            |
|               |        |               |             |           |           |               | embeddingsfortheinputpatches. |     |        |               | Togetherthesechanges |          |            |
| sub-problems. | First, | the           | ability     | to read   | with high | fidelity      |                               |     |        |               |                      |          |            |
tothestandardViTinputsprovidetwomajoradvantagesin
| while also   | building     | rich | high-level | representations |          | poses      |                      |        |         |                                |               |       |         |
| ------------ | ------------ | ---- | ---------- | --------------- | -------- | ---------- | -------------------- | ------ | ------- | ------------------------------ | ------------- | ----- | ------- |
|              |              |      |            |                 |          |            | termsofrobustnessto: |        |         | (1)extremeaspectratios,whichis |               |       |         |
| a difficult  | optimization |      | problem.   | Second,         | encoding | text-      |                      |        |         |                                |               |       |         |
|              |              |      |            |                 |          |            | common               | in the | domains | that                           | we experiment | with, | and (2) |
| heavy inputs | (e.g.        | long | documents) | involves        |          | processing |                      |        |         |                                |               |       |         |
on-the-flychangestothesequencelengthandresolution.
| high-resolution |          | images        | with variable | aspect | ratios. | State-  |     |     |     |     |     |     |     |
| --------------- | -------- | ------------- | ------------- | ------ | ------- | ------- | --- | --- | --- | --- | --- | --- | --- |
| of-the-art      | document | understanding |               | models | (Huang  | et al., |     |     |     |     |     |     |     |
2.3.Pretraining
2022)thereforerelyonthecombinationof(possiblynoisy)
OCRoutputswithlowresolutionimages.
|     |     |     |     |     |     |     | The goal | of pretraining |     | is for | Pix2Struct |     | to represent |
| --- | --- | --- | --- | --- | --- | --- | -------- | -------------- | --- | ------ | ---------- | --- | ------------ |
theunderlyingstructureoftheinputimage.Tothatend,we
| We show | the components |     | of Pix2Struct |     | that | address |     |     |     |     |     |     |     |
| ------- | -------------- | --- | ------------- | --- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
createself-supervisedpairsofinputimagesandtargettext
thesechallenges.Section2.2discussesmodificationstothe
|     |     |     |     |     |     |     | from web | pages. | For | each page | in the | pretraining | corpus, |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------ | --- | --------- | ------ | ----------- | ------- |
transformerinputstohandlevariableaspectratiosandreso-
|     |     |     |     |     |     |     | we start | by collecting |     | its HTML | source | and | a screenshot |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------- | --- | -------- | ------ | --- | ------------ |
lutions.Section2.3detailsourproposedscreenshotparsing
objectiveandSection2.4describescurriculumlearningfor usingaviewportof1024x1024.
more robust transfer learning. Finally, Section 2.5 shows Screenshot parsing inputs & outputs The screenshot
howPix2Structconsumestextualandvisualinputsfor
andHTMLaremodifiedtoensurerichanddenselearning
downstreamtasks(e.g. questionsandimages)inthesame signal during pretraining. These modifications provide a
spacebyrenderingtextinputsontoimages. reasonable trade-off between preserving the semantics of
thepageandrequiringapracticaldecodersequencelength.
2.2.Architecture
|     |     |     |     |     |     |     | We condense | the | HTML | DOM | tree | by (1) only | keeping |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ---- | --- | ---- | ----------- | ------- |
Pix2Struct is an image-encoder-text-decoder based nodeswithvisibleelementsordescendantswithvisibleel-
on ViT (Dosovitskiy et al., 2021). While the bulk ementsand(2)ifanodedoesnotcontainvisibleelements
of the model is fairly standard, we propose one small anditonlyhasasinglechild,replacingthesingletonchild
3

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
<<<Python>
|     |     |     |     |     |     |     | <img_src=py_logo.png |     |     | img_alt=Python>> |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | --- | ---------------- | --- | --- | --- |
<<C++>
|     |     |     |     | :   |     |     | →                     |     |     |               |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --- | ------------- | --- | --- | --- |
|     |     |     |     |     |     |     | <img_src=cpp_logo.png |     |     | img_alt=C++>> |     |     |     |
<<Java>
|     |     |     |     |     |     |     | <img_src=java_logo.png |     |     | img_alt=Java>> |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- | -------------- | --- | --- | --- |
<Submit>>
Figure3: Toyillustrationofinput-outputpairs(right)sampledfromtheoriginalwebpage(left).
withanygrandchildrentoremovechainednesting. Ineach effect where (1) pretraining is more stable and converges
node,weonlyusethetext,alongwithfilenamesandalt-text faster, and (2) we observe better finetuning performance,
ofimages. Muchmoreinformationcouldberetained(e.g. as discussed in Section 5. We create images of text snip-
element tags, style, titles and URLs) in future work. The pets with random colors and fonts. The model is simply
decoder sequence length is further reduced by finding the trainedtodecodetheoriginaltext(seeAppendixEforex-
largest linearized subtree that fits within a predefined se- amples). This type of curriculum learning was also used
quencelength. Aboundingboxindicatingtheregioncov- inDessurt(Davisetal.,2022)andcanalsobeviewedasa
eredbythechosensubtreeisalsodrawnonthescreenshot. simplifiedversionofDonut’spretraining.
| For better | context | modeling, |     | we introduce |     | a BART- |     |     |     |     |     |     |     |
| ---------- | ------- | --------- | --- | ------------ | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
2.5.Finetuning
| like (Lewis | et al., | 2020) | learning | signal | by masking | 50% |     |     |     |     |     |     |     |
| ----------- | ------- | ----- | -------- | ------ | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
ofthetextanddecodingtheentiresubtree. Themaskedre- Finetuning Pix2Structisstraightforwardandlargelya
gionsarerandomlysampledspansoftextfromthechosen matterofpreprocessingthedownstreamdatatounambigu-
subtreewherewerendermasks(Figure3).
ouslyreflectthetaskintheimageinputsandtextoutputs,
|            |            |          |             |     |            |         | analogous                                  | to the way     | T5 (Raffel | et  | al., 2020) | is used         | for |
| ---------- | ---------- | -------- | ----------- | --- | ---------- | ------- | ------------------------------------------ | -------------- | ---------- | --- | ---------- | --------------- | --- |
| Comparison | to         | existing | pretraining |     | strategies | Our     |                                            |                |            |     |            |                 |     |
|            |            |          |             |     |            |         | text-based                                 | tasks. In this | section,   | we  | cover      | the preprocess- |     |
| proposed   | screenshot | parsing  | seamlessly  |     | integrates | signals |                                            |                |            |     |            |                 |     |
|            |            |          |             |     |            |         | ingstrategiesforthetasksdescribedinTable4. |                |            |     |            | Examples        |     |
reminiscentofseveralwell-knownpretrainingstrategies:
ofthispreprocessingareshowninFigure1.
| • Recovering | the | unmasked | parts | of  | the parse | is simi- |     |     |     |     |     |     |     |
| ------------ | --- | -------- | ----- | --- | --------- | -------- | --- | --- | --- | --- | --- | --- | --- |
Captioningisthemoststraightforward,sincetheinputim-
| lar to OCR, | a   | prerequisite | skill | for | understanding | lan- |     |     |     |     |     |     |     |
| ----------- | --- | ------------ | ----- | --- | ------------- | ---- | --- | --- | --- | --- | --- | --- | --- |
ageandtheoutputtextcanbedirectlyused(asinTextCaps,
| guage. | OCR | pretrainingwas |     | proposedinDonut |     | which |     |     |     |     |     |     |     |
| ------ | --- | -------------- | --- | --------------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
usessyntheticrenderingsorOCRoutputs. InFigure3, Screen2Words). Inthecasewherethefocusofthecaption
|     |     |     |     |     |     |     | is a specific | bounding | box (as | in Widget | Captioning), |     | we  |
| --- | --- | --- | --- | --- | --- | --- | ------------- | -------- | ------- | --------- | ------------ | --- | --- |
predicting<C++>exemplifiesthislearningsignal.
drawthetargetboundingboxontheimageitself.
| • Recovering | the | masked | parts | of the | parse | is much like |     |     |     |     |     |     |     |
| ------------ | --- | ------ | ----- | ------ | ----- | ------------ | --- | --- | --- | --- | --- | --- | --- |
masked language modeling (Devlin et al., 2019). A Forvisualquestionanswering(asinOCR-VQA,ChartQA,
|       |            |         |     |        |         |            | DocVQA, | InfographicsVQA), |     | while | multimodal |     | models |
| ----- | ---------- | ------- | --- | ------ | ------- | ---------- | ------- | ----------------- | --- | ----- | ---------- | --- | ------ |
| major | difference | is that | the | visual | context | often pro- |         |                   |     |       |            |     |        |
vides additional powerful cues. In Figure 3, predict- typicallyreserveaspecializedtextchannelforthequestion,
ing<Python>exemplifiesthissignal. we opt to instead directly render the question as a header
atthetopoftheoriginalimage.Pix2Structreadsboth
| • Recovering | the | alt-text | from | images | is a common | pre- |     |     |     |     |     |     |     |
| ------------ | --- | -------- | ---- | ------ | ----------- | ---- | --- | --- | --- | --- | --- | --- | --- |
thequestionandtheimagejointlyviathevisualmodality.
| training | strategy | for image | captioning |     | (Sharma | et al., |     |     |     |     |     |     |     |
| -------- | -------- | --------- | ---------- | --- | ------- | ------- | --- | --- | --- | --- | --- | --- | --- |
Thisstrategyisanalogoustothecommonpracticeofsim-
| 2018; | Wang | et al., 2022a; | Chen | et al., | 2022c). | A ma- |     |     |     |     |     |     |     |
| ----- | ---- | -------------- | ---- | ------- | ------- | ----- | --- | --- | --- | --- | --- | --- | --- |
plyconcatenatingallinputsduringfinetuningofpretrained
| jor difference |                                       | is that the | model    | is permitted |        | to use the  |              |                  |        |     |           |         |       |
| -------------- | ------------------------------------- | ----------- | -------- | ------------ | ------ | ----------- | ------------ | ---------------- | ------ | --- | --------- | ------- | ----- |
|                |                                       |             |          |              |        |             | text models, | first proposed   | in     | GPT | (Radford  | et al., | 2018) |
| web page       | as                                    | additional  | context. | In           | Figure | 3, predict- |              |                  |        |     |           |         |       |
|                |                                       |             |          |              |        |             | and has      | been the default | method | in  | NLP since | then.   | Intu- |
| ingimg         | alt=C++exemplifiesthislearningsignal. |             |          |              |        |             |              |                  |        |     |           |         |       |
itively,thisstrategyiseffectivebecausePix2Structhas
Appendix F contains more details including examples of been pretrained to be sensitive to long-range interactions
screenshotspairedwiththeirgoldandpredictedparses. between various parts of the input image. In the case of
|     |     |     |     |     |     |     | multiple | choice answers | (as | in AI2D), | we  | also render | the |
| --- | --- | --- | --- | --- | --- | --- | -------- | -------------- | --- | --------- | --- | ----------- | --- |
choicesintheheaderaspartofthequestion.
2.4.Warmingupwithareadingcurriculum
While we can directly pretrain Pix2Struct on the The most complex scenario is RefExp, where the task is
|            |         |       |         |      |       |              | choosing | between UI | components | that | a natural | language |     |
| ---------- | ------- | ----- | ------- | ---- | ----- | ------------ | -------- | ---------- | ---------- | ---- | --------- | -------- | --- |
| screenshot | parsing | task, | we find | that | doing | this naively |          |            |            |      |           |          |     |
canresultininstabilityandslowlearning. However,ifwe expression could be referring to. For each candidate, we
|              |     |          |         |          |       |         | create a | training instance | where | the | input | image contains |     |
| ------------ | --- | -------- | ------- | -------- | ----- | ------- | -------- | ----------------- | ----- | --- | ----- | -------------- | --- |
| first expose | the | model to | a short | “warmup” | stage | of sim- |          |                   |       |     |       |                |     |
ply learning to read, we find a strong curriculum learning theboundingboxandreferringexpression,andthedecod-
4

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
ing target is “true” or “false”. We sample five negative Wangetal.,2022a),ortrainwithvalidationdata(Lietal.,
candidates per positive candidate during training. During 2021a). For fair comparison and ease of experimentation,
inference,wepickthecandidateforwhichthemodelgen- wefocusonsingle-modelandsingle-taskbaselinestrained
erates“true”withthehighestscore.4 onstandardsplits.Several(per-task)SotA(Lietal.,2021b;
Masry et al., 2022) use domain-specific inputs (e.g. view
hierarchiesforUIsorgolddatatablesforcharts)makingit
3.ExperimentalSetup
difficulttoapplythemtootherdomains. Forastrong,con-
3.1.Benchmarks sistentvisualbaselineacrossdomains,wefinetunedDonut
ontaskswhereapurelyvisualbaselinewasunavailable.5
We evaluate Pix2Struct on multiple benchmarks for
visually-situated language understanding across four do-
4.Results
mains: illustrations, user interfaces, natural images, and
documents.Sincewearethefirsttoaggregatedatasetswith
Table1comparesPix2Structwithpriorwork.
this scope, we optimized for diversity in domains and in
task-format.Evaluationisrestrictedtostandardsplitswith-
4.1.Illustrations
outadditionallabeleddata.Table4inAppendixCprovides
asummaryofthedatasetswithdetailsinSection4. ChartQA(Masryetal.,2022)isaVQAdatasetwithques-
tionsbasedoncharts,i.e. visualrepresentationsoftabular
Weuseevaluationmetricsasdefinedintheoriginalpapers:
data.6. VisionTaPas(Masryetal.,2022),thecurrentSotA,
(a)averagenormalizedLevenshteinsimilarity(ANLS)for
is apipeline which operateson data tablespredicted from
DocVQAandInfographicVQA,(b)exactmatch(EM)for
thegivencharts. Itconsistsof(1)aViTencoderforencod-
AI2D,RefExp,andOCR-VQA,(c)relaxedaccuracy(RA)
ing the chart image, (2) a TaPas encoder for encoding the
forChartQA,and(d)CIDErforthegenerationtasks.
questionandthedatatable,and(3)across-modalencoder.
Incontrast,Pix2Structdoesnotrelyontableextractors
3.2.ImplementationandBaselines
andusesthechartdirectly—improvingtheSotAfrom45.5
Pretraining We pretrain two model variants: (a) a base to58.6withthelargevariant.
modelwith282Mparametersincluding12encoderand12
AI2D (Kembhavi et al., 2016) contains multiple choice
decoder layers with a hidden size of 768, and (b) a large
questionsbasedonillustrativesciencediagrams(aboutge-
modelwith1.3Bparametersincluding18layerswithahid-
ologicalprocesses, biologicalstructuresetc.). Thedataset
densizeof1536.Bothmodelshavethesamewarmupstage
comeswithtrainandtestsplits.Wesetaside1%ofthetrain
using text rendered from BooksCorpus (Zhu et al., 2015)
split for validation. The current SotA DQA-NET (Kemb-
lasting 30K steps with a maximum input sequence length
havietal.,2016)focusesonmodelingentityrelationships
of 128 patches. The base model is then pretrained further
via a pipeline of tools for extracting arrows, blobs, and
for 270K steps with the screenshot parsing objective us-
other visual elements. Pix2Struct-Large outperforms
ing a batch size of 2048 on 64 Google Cloud TPUs. The
DQA-NETandDonutby3.6and11.27pointsrespectively
largemodelispretrainedfor170Kstepswithabatchsize
withoutanydomain-specificmodifications.
of1024on128GoogleCloudTPUs. Bothmodelsusean
input sequence length of 2048 patches and are optimized OCR-VQA(Mishraetal.,2019)isaVQAdatasetonim-
usingAdafactor(Shazeer&Stern,2018).Thelearningrate ages of book covers. The questions are based on book
schedule uses a linear warmup of 1000 steps to 0.01, fol- metadatasuchastitle,author,genreetc. Muchofworkon
lowedbycosinedecayto0. Thedecodersequencelength OCR-VQA,includingthepipelineSotALATr(Bitenetal.,
is128tokens,andwechoosepretrainingtargetstohaveat 2022),usesoff-the-shelfOCR.Recentwork,GIT2(Wang
most1024characters. Asareferencepoint,thebasemodel etal.,2022a),thecurrentSotA,ispretrainedon12.9Bim-
reaches 30BLEUandthelargemodelreaches 32BLEU age caption pairs. Their final finetuning stage is preceded
on the pretraining validation set. Details about finetuning by intermediate finetuning on eight VQA datasets includ-
canbefoundinAppendixD. ingVQAv2(Goyaletal.,2017),VizWiz-VQA(Chenetal.,
2022a),andOCR-VQA(Mishraetal.,2019)amongstoth-
Baselines Across all tasks, we found a large number
ers. Despitenotusingmorelabeledtrainingdata, weout-
of methods which could serve as baselines. We compare
performGIT2byalmost1point.
Pix2Struct against state of the art (SotA) methods in
eachdomain(seeSection4formethoddescriptions). Sev- 5ExceptRefExpduetothecomplexityinference.
eralmethodsusemodelensembles,multitaskwithlabeled 6Weevaluateonthetaskwithoutthegolddatatable.
training data from other datasets (Powalski et al., 2021;
4orlowestscoreifsomethingotherthan“true”wasgenerated
5

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
|        |     |             |     |     |         |     |      | OCR | Ref | Widget | Screen2 | Text |        | Info |
| ------ | --- | ----------- | --- | --- | ------- | --- | ---- | --- | --- | ------ | ------- | ---- | ------ | ---- |
| Method |     | Pretraining |     |     | ChartQA |     | AI2D |     |     |        |         |      | DocVQA |      |
|        |     |             |     |     |         |     |      | VQA | Exp | Cap    | Words   | Caps |        | VQA  |
Stateoftheart (VTP) (DQAN) (LATr) (UIB) (VUT) (VUT) (PaLI) (UDOP) (UDOP)
-
| w/pipelines |     |                 |     |     |     | 45.5 | 38.5 | 67.5 | 90.8 | 97.0 | 64.3 | 160.4 | 84.7 | 47.4 |
| ----------- | --- | --------------- | --- | --- | --- | ---- | ---- | ---- | ---- | ---- | ---- | ----- | ---- | ---- |
| GIT2        |     | Imagecaptioning |     |     |     | -    | -    | 70.3 | -    | -    | -    | 145.0 | -    | -    |
ylnolexiP Donut OCR 41.8 30.8 66.0 - 127.4 56.4 74.4 67.5 11.6
Pix2Struct
Base Screenshotparsing 56.0 40.9 69.4 92.2 133.1 107.0 88.0 72.1 38.2
Large Screenshotparsing 58.6 42.1 71.3 94.2 136.7 109.4 95.5 76.6 40.0
Table 1: Pix2Struct outperforms prior visual methods on 8 out of 9 benchmarks with SotA results on 6. While
GIT2’simagecaptioningpretrainingunderstandablyhelpsonTextCaps,screenshotparsingtransferstoawidervarietyof
downstreamtasks. TheindividualpipelineSotAmethodsaredescribedinSection4withfullresultsinAppendixB.
4.2.UIs ing (Section 2.3) while using a fraction of the data used
|                  |         |            |             |     |         |          |        | for pretraining |     | GIT2  | and PaLI. | These        | results | suggest that |
| ---------------- | ------- | ---------- | ----------- | --- | ------- | -------- | ------ | --------------- | --- | ----- | --------- | ------------ | ------- | ------------ |
| RefExp           | (Bai et | al., 2021) | Given       | a   | natural | language | refer- |                 |     |       |           |              |         |              |
|                  |         |            |             |     |         |          |        | Pix2Struct      |     | could | further   | benefit from | scaling | in pre-      |
| ring expression, |         | an app     | screenshot, |     | and a   | set of   | compo- |                 |     |       |           |              |         |              |
trainingdataandmodelsize.
nents(viaboundingboxesonthescreenshot),thegoalisto
| retrievethecomponentthattheexpressionrefersto. |     |     |     |     |     |     | UIB- |     |     |     |     |     |     |     |
| ---------------------------------------------- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
4.4.Documents
| ert (Bai | et al., | 2021), | the current | SotA, | is  | pretrained | on  | a   |     |     |     |     |     |     |
| -------- | ------- | ------ | ----------- | ----- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
combinationofinputsfrommobileappsincludingscreen- DocVQA (Mathew et al., 2021) is a dataset of questions
shots,OCRtext,andAndroidviewhierarchies. Ourmod- aboutscanneddocuments,7
includingtypewritten,printed,
elssubstantiallyourperformUIBertby1.4and3.4%abso- handwritten and born-digital text. Pix2Struct-Large
lute,withPix2Struct-LargesettingthenewSotA. outperformsDonut,thepreviousvisualSotAonDocVQA
|     |     |     |     |     |     |     |     | by 9 | points. | Top-performing |     | single-task | methods | like |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ------- | -------------- | --- | ----------- | ------- | ---- |
WidgetCaptioning(Lietal.,2020b)isanimagecaption-
UDOP(Tangetal.,2022)(ANLS84.7)typicallyusethree
ingtaskwheretheinputisanappscreenshotannotatedwith
|                                        |                                          |     |                            |     |     |           |     | components: |      | (a) an       | off-the-shelf | OCR       | system,        | (b) pre-    |
| -------------------------------------- | ---------------------------------------- | --- | -------------------------- | --- | --- | --------- | --- | ----------- | ---- | ------------ | ------------- | --------- | -------------- | ----------- |
| asingleboundingboxdenotingawidget(e.g. |                                          |     |                            |     |     | abuttonor |     |             |      |              |               |           |                |             |
|                                        |                                          |     |                            |     |     |           |     | trained     | text | and image    | encoders,     | and       | (c) additional | pre-        |
| ascrollbar).                           | Thecaptiondescribesthefunctionalityofthe |     |                            |     |     |           |     |             |      |              |               |           |                |             |
|                                        |                                          |     |                            |     |     |           |     | training    | on   | the IIT-CDIP | scanned       | documents |                | corpus. De- |
| widget(e.g.                            | findlocation).                           |     | VUT(Lietal.,2021b),thecur- |     |     |           |     |             |      |              |               |           |                |             |
spiteusingpurelyvisualrepresentationsandnoin-domain
rentSotAusesaspecializedUIencodercombiningimages,
|          |        |     |      |              |     |             |     | pretraining |     | data, Pix2Struct |     | achieves | competitive | per- |
| -------- | ------ | --- | ---- | ------------ | --- | ----------- | --- | ----------- | --- | ---------------- | --- | -------- | ----------- | ---- |
| bounding | boxes, | and | view | hierarchies. |     | Pix2Struct- |     |             |     |                  |     |          |             |      |
LargeimprovestheSotACIDErfrom127.4to136.7. formance(ANLS76.6).
|     |     |     |     |     |     |     |     | InfographicVQA |     | (Mathew |     | et al., 2022) | is  | a dataset of |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------- | --- | ------- | --- | ------------- | --- | ------------ |
Screen2Words(Wangetal.,2021a)isanimagecaptioning
|            |     |          |        |            |     |         |         | questionsaboutinfographicsfromtheweb. |     |     |     |     | Auniquechal- |     |
| ---------- | --- | -------- | ------ | ---------- | --- | ------- | ------- | ------------------------------------- | --- | --- | --- | --- | ------------ | --- |
| task where | the | input is | an app | screenshot |     | and the | caption |                                       |     |     |     |     |              |     |
lengeofthisdatasetisitslargeimageswithextremeaspect
describesthefunctionalityofthepage(seeFigure1foran
|           |                                       |     |     |     |     |     |     | ratios.      | Donut | scales images |     | to a fixed           | aspect | ratio, which |
| --------- | ------------------------------------- | --- | --- | --- | --- | --- | --- | ------------ | ----- | ------------- | --- | -------------------- | ------ | ------------ |
| example). | Pix2Struct-Largeimprovesthestateofthe |     |     |     |     |     |     |              |       |               |     |                      |        |              |
|           |                                       |     |     |     |     |     |     | we speculate |       | is the cause  | of  | its poor performance |        | with an      |
artCIDErfrom64.3to109.4.
|     |     |     |     |     |     |     |     | ANLS | of 11.6. | Pix2Struct-Large |     |     | sets the | state of the |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | -------- | ---------------- | --- | --- | -------- | ------------ |
artamongstvisualmodelswithanANLSof40.
4.3.NaturalImages
|                  |           |      |          |       |             |        |        | For both                          | DocVQA | and | InfographicVQA, |     | text-only      | base- |
| ---------------- | --------- | ---- | -------- | ----- | ----------- | ------ | ------ | --------------------------------- | ------ | --- | --------------- | --- | -------------- | ----- |
| TextCaps         | Recently, |      | GIT2     | (5.1B | parameters) | and    | PaLI   |                                   |        |     |                 |     |                |       |
|                  |           |      |          |       |             |        |        | linesareatornearthestateoftheart. |        |     |                 |     | AT5-basedmodel |       |
| (17B parameters) |           | have | advanced | the   | state       | of the | art on |                                   |        |     |                 |     |                |       |
(T5+2D+U)with2Dpositionalbiases(Borchmannetal.,
| TextCaps | by pretraining |     | on 10B+ | image-caption |     |     | pairs ex- |     |     |     |     |     |     |     |
| -------- | -------------- | --- | ------- | ------------- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
2021)achievesANLSof81onDocVQAand46.1onInfo-
| tracted | from | the web. | PaLI | (CIDEr | 135.4) | and | GIT2 |     |     |     |     |     |     |     |
| ------- | ---- | -------- | ---- | ------ | ------ | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
graphicVQA.Thisisinpartduetothetext-heavynatureof
(CIDEr145)showcomparableperformancewithoutOCR
thedata(especiallyDocVQA)wherevisualcontextplaysa
| inputs.        | PaLI | achieves  | SotA       | (CIDEr | 160.4) | performance |        |        |       |              |        |            |            |     |
| -------------- | ---- | --------- | ---------- | ------ | ------ | ----------- | ------ | ------ | ----- | ------------ | ------ | ---------- | ---------- | --- |
|                |      |           |            |        |        |             |        | lesser | role, | and the more | mature | pretrained | text-based | en- |
| when finetuned |      | with OCR, | indicating |        | that   | even for    | large- |        |       |              |        |            |            |     |
coderscandotheheavylifting.
scalemethods,end-to-endpixel-onlyperformancelagsbe-
hind pipeline SotA. While their image captioning-based Common trends Overall, Pix2Struct outperforms
pretraining understandably improves TextCaps, previous Donut in all tasks, underscoring the effectiveness of our
| work (Kim | et  | al., 2022) | shows | that | captioning |     | may not |     |     |     |     |     |     |     |
| --------- | --- | ---------- | ----- | ---- | ---------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
7from
|          |          |         |     |       |             |     |       |     | the | UCSF Industry |     | Documents | Library | https:// |
| -------- | -------- | ------- | --- | ----- | ----------- | --- | ----- | --- | --- | ------------- | --- | --------- | ------- | -------- |
| transfer | to other | domains |     | (e.g. | documents). |     | More- |     |     |               |     |           |         |          |
www.industrydocuments.ucsf.edu
| over, screenshot |     | parsing | subsumes |     | signals | from | caption- |     |     |     |     |     |     |     |
| ---------------- | --- | ------- | -------- | --- | ------- | ---- | -------- | --- | --- | --- | --- | --- | --- | --- |
6

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
|             |     |     | Doc  | Widget     |          |      |     |               |     |     |     |          |     |     |
| ----------- | --- | --- | ---- | ---------- | -------- | ---- | --- | ------------- | --- | --- | --- | -------- | --- | --- |
| Pretraining |     |     |      |            | TextCaps |      |     | )%(hctaMtcaxE | 60  |     |     |          |     |     |
|             |     |     | VQA  | Captioning |          |      |     |               |     |     |     |          |     |     |
| Full        |     |     | 67.8 | 137.5      |          | 84.2 |     |               | 40  |     |     |          |     |     |
| –Warmup     |     |     | 56.2 | 128.0      |          | 71.7 |     |               |     |     |     |          |     |     |
| –Masking    |     |     | 55.7 | 129.4      |          | 77.4 |     |               | 20  |     |     | Variable |     |     |
Padded
| –ScreenshotParsing |     |     | 12.2 | 35.1 |     | 24.2 |     |     |     |     |     |     |     |     |
| ------------------ | --- | --- | ---- | ---- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
Stretched
|         |                                   |     |     |     |     |           |     |     | 0   | 10k |     | 20k | 30k |     |
| ------- | --------------------------------- | --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| Table2: | Ablationsofpretrainingcomponents. |     |     |     |     | Eachabla- |     |     |     |     |     |     |     |     |
Trainingsteps(Warmupstage)
tionisamodificationwithrespecttothefullmodel,while
keepingthetotalnumberofpretrainingstepsconstant.
|     |     |     |     |     |     |     | Figure | 4:  | Our variable-resolution |     |     | inputs prevent |     | aspect- |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | ----------------------- | --- | --- | -------------- | --- | ------- |
ratiodistortionwhileminimizingpadding.
| pretraining.                            | Wealsoadvancethesingle-taskstateoftheart |     |     |     |     |           |     |     |     |     |     |     |     |     |
| --------------------------------------- | ---------------------------------------- | --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| onsixofninebenchmarksacrossfourdomains. |                                          |     |     |     |     | Scalingup |     |     |     |     |     |     |     |     |
curacy. The‘padded’variantmaintainstheoriginalaspect
frombasetolargeresultsinconsiderableimprovementson ratio, but introduces significant padding, which sacrifices
alltasksdespitethebasemodelbeingtrainedfor3×more
|     |     |     |     |     |     |     | the | effective | resolution. | The | ‘stretched’ | variant, | typically |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | ----------- | --- | ----------- | -------- | --------- | --- |
iterations than the large model. Previous work (Liu et al., used in ViT, introduces no padding but distorts the origi-
2019;Raffeletal.,2020)hasshownthatlargebatchsizes
|     |     |     |     |     |     |     | nal | image. | Our variable-resolution |     |     | inputs get | the | best of |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ----------------------- | --- | --- | ---------- | --- | ------- |
andmanytrainingstepscontributegreatlytothequalityof
bothworldsbymaintainingtheoriginalaspectratiowhile
the pretrained model. Results indicate that further scaling maximally utilizing the budget specified by the sequence
upofPix2Structisapromisingdirection.
length. ExperimentsinAppendixAshowthatthisbenefit
|     |     |     |     |     |     |     | leads | to  | more effective | learning, | even | for a | task as | simple |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | -------------- | --------- | ---- | ----- | ------- | ------ |
5.Analysis
astranscribingtextintheinputimage.
| Ablating | pretraining | objectives |     | Table | 2 analyzes | the |     |     |     |     |     |     |     |     |
| -------- | ----------- | ---------- | --- | ----- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
6.Discussion
| importance | of each | component |     | of our | pretraining | recipe |     |     |     |     |     |     |     |     |
| ---------- | ------- | --------- | --- | ------ | ----------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
onDocVQA,WidgetCaptioning,andTextCapsvalidation
|     |     |     |     |     |     |     | This | section | lays out | some | of  | the challenges | in  | train- |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------- | -------- | ---- | --- | -------------- | --- | ------ |
sets. The full pretraining method consists of a warmup inggeneral-purposevisuallanguageunderstandingmodels,
| reading stage | on the | BooksCorpus |     | followed | by  | pretrain- |     |     |     |     |     |     |     |     |
| ------------- | ------ | ----------- | --- | -------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
anddiscussaroadmapforfuturework.
| ing using  | the screenshot |          | parsing | objective. | For     | these ex- |            |     |             |     |          |                  |     |     |
| ---------- | -------------- | -------- | ------- | ---------- | ------- | --------- | ---------- | --- | ----------- | --- | -------- | ---------------- | --- | --- |
|            |                |          |         |            |         |           | Resolution |     | Like Donut, |     | we found | that pretraining |     | and |
| periments, | we use         | the base | variant | with       | a total | of 100K   |            |     |             |     |          |                  |     |     |
stepsofpretrainingincluding30Kwarmupstepsfollowed finetuningperformanceareextremelysensitivetotheinput
|              |               |     |          |     |            |       | resolutions.9 |     | Thedifficultyinusinghigh-resolutionimages |     |     |     |     |     |
| ------------ | ------------- | --- | -------- | --- | ---------- | ----- | ------------- | --- | ----------------------------------------- | --- | --- | --- | --- | --- |
| by 70K steps | of screenshot |     | parsing. | The | screenshot | pars- |               |     |                                           |     |     |     |     |     |
ing ablation removes the screenshot parsing stage alto- has been a bottleneck for pixel-only models since higher
resolutionsoftenleadtolongersequencelengths.Thisbot-
getherandusesanextendedwarmupstageof100Ksteps.
|     |     |     |     |     |     |     | tleneck | has | in part been | responsible |     | for the | dominance | of  |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- | ------------ | ----------- | --- | ------- | --------- | --- |
Thewarmupablationskipsthewarmupstageanddirectly
pretrains from random initialization for 100K steps. The OCR-based pipelines which are able to use lower image
|     |     |     |     |     |     |     | resolutions |     | due to a | dedicated | text | encoder.10 | However, |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | -------- | --------- | ---- | ---------- | -------- | --- |
maskingablationuses30Kstepswarmupfollowedby70K
Pix2Struct
stepsofscreenshotparsingwithoutmasking.8 steady progress with Donut and combined
|     |     |     |     |     |     |     | with | recent | progress | in long | range | transformers |     | (Press |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------ | -------- | ------- | ----- | ------------ | --- | ------ |
The biggest drop in performance comes from ablating the et al., 2022) provides hope that pixel-only models will
screenshotparsingstage,effectivelyreducingthepretrain-
bridgethegapwithOCR-basedpipelines.
| ingtoreadinglineartext. |            |     | Ablatingthewarmupandmask- |     |            |      |     |        |        |         |         |         |            |     |
| ----------------------- | ---------- | --- | ------------------------- | --- | ---------- | ---- | --- | ------ | ------ | ------- | ------- | ------- | ---------- | --- |
|                         |            |     |                           |     |            |      | The | visual | web As | a first | attempt | towards | a general- |     |
| ing is nearly           | equivalent |     | on DocVQA                 |     | and Widget | Cap- |     |        |        |         |         |         |            |     |
tioning while the warmup is slightly more important in purposevisuallanguageunderstandingmodel,wefocused
|     |     |     |     |     |     |     | on  | simplicity | both | in terms | of how | we use | the | HTML |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | ---- | -------- | ------ | ------ | --- | ---- |
TextCaps.Overall,ourresultsseemtoindicatethatreading
andunderstandingvisually-situatedlanguageisacomplex source and our choice for the pretraining corpus, C4—a
probleminvolvingskillsincludingrecognizingtext,under- known public corpus used in previous work (Raffel et al.,
|     |     |     |     |     |     |     | 2020) | that | is significantly |     | smaller | and narrower | than | cor- |
| --- | --- | --- | --- | --- | --- | --- | ----- | ---- | ---------------- | --- | ------- | ------------ | ---- | ---- |
standinglanguage,andincorporatingvisualcontext.
|                                   |     |     |     |                 |     |     | porausedtotrainthelargestlanguagemodelstoday. |     |               |      |        |            |     | How-    |
| --------------------------------- | --- | --- | --- | --------------- | --- | --- | --------------------------------------------- | --- | ------------- | ---- | ------ | ---------- | --- | ------- |
| Ablatingvariable-resolutioninputs |     |     |     | Figure4compares |     |     |                                               |     |               |      |        |            |     |         |
|                                   |     |     |     |                 |     |     | ever,                                         | web | data includes | even | richer | multimodal |     | signals |
variouswaystoconvertinputimagesintoaconstantnum- such as videos and interactions. We posit that future ver-
| berofpatches. | Thisablationisperformedonthewarmup |     |     |     |     |     |     |     |     |     |     |     |     |     |
| ------------- | ---------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
9SeeAppendixAforaconcretecomparison.
| stage (Section | 2.4), | where | we  | measure | full sequence | ac- |     |     |     |     |     |     |     |     |
| -------------- | ----- | ----- | --- | ------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
10OCR
|     |     |     |     |     |     |     |     |     | pipelines, while | noisy, | often | result in | manageable | se- |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | ------ | ----- | --------- | ---------- | --- |
8Allmodelsusethesamehyperparameters.
quencelengthsforlarge-scaletextencoders.
7

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
sions of general-purpose visual language understanding bile and web apps. While some models use image-only
modelswillbenefitfrombetterdatacuration.Thisopportu- inputs (Liu et al., 2018; Chen et al., 2020), higher accu-
nityalsocomeswithacaveat: justliketext-basedmodels, racyapproachestendtobenefitfromoften-noisystructures
we must be careful of harmful content on the web, which of view hierarchies (Li et al., 2020a) and element anno-
multimodalmodelswouldalsobesensitiveto. tations, e.g. UIBert (Bai et al., 2021), ActionBert (He
|            |                                       |             |         |                |               |            | etal.,2021),VUT(Lietal.,2021b). |                      |             | Oneexceptioniscon- |            |             |
| ---------- | ------------------------------------- | ----------- | ------- | -------------- | ------------- | ---------- | ------------------------------- | -------------------- | ----------- | ------------------ | ---------- | ----------- |
| Generality | Whilewehavefocusedongeneralpixel-only |             |         |                |               |            |                                 |                      |             |                    |            |             |
|            |                                       |             |         |                |               |            | current work                    | (Li & Li,            | 2023) which | achieves           |            | comparable  |
| models, we | do acknowledge                        |             | that    | using          | OCR-pipelines | or         |                                 |                      |             |                    |            |             |
|            |                                       |             |         |                |               |            | performance                     | with image-only      | inputs.     |                    | The screen | parsing     |
| metadata   | can be                                | appropriate | or      | even necessary |               | in certain |                                 |                      |             |                    |            |             |
|            |                                       |             |         |                |               |            | task (Wu                        | et al., 2021), while | similar     | in                 | name,      | is an amal- |
| domains.   | For NLP,                              | the         | scaling | of pretrained  |               | text based |                                 |                      |             |                    |            |             |
gamationofpipelinesoverdomain-specificstructuresthat
modelshasledtonotonlysimplermodelarchitecturesand
arenotintendedtoproducetransferablerepresentations.
| preprocessing, | but | also emergent |     | abilities | on  | newer tasks |     |     |     |     |     |     |
| -------------- | --- | ------------- | --- | --------- | --- | ----------- | --- | --- | --- | --- | --- | --- |
whichwerehithertoconsideredfartoodifficult(Weietal., Natural image understanding Pix2Seq uses the image-
2022). Ageneral-purposemodelmayalsoenablebroader to-text architecture for core vision tasks such as ob-
applicationsforvisuallanguage,e.g. fillinginmissingac- ject detection and instance segmentation (Chen et al.,
cessibilityannotations(Zhangetal.,2021). Finally, given 2022b; 2021). Additionally, a variety of model architec-
thattheoverwhelmingmajorityofpriorworkhasleveraged tures(Singhetal.,2019;Sidorovetal.,2020;Wangetal.,
OCR-basedfeatures, itseemsnecessarytoadvanceOCR- 2020) and objectives (Yang et al., 2021) have been pro-
free alternatives (as this paper does) in order to enable a posed for understanding natural images containing short
clearer longer-term understanding around the proper role segments of text (e.g. street signs). The predominant
for OCR. The broader objective of this work is to bring sourceofpretrainingdatahasbeenimage-captionpairsof-
pretraining for visually-situated language understanding a ten in conjunction with the output of OCR (Chen et al.,
stepclosertotext-basedcounterpartsandpavethewayfor 2022c;Yangetal.,2021). GIT2(Wangetal.,2022a), the
similarbenefitsfromdataandmodelscaling. pixel-only SoTA, learns from 12.9 billion image-caption
|     |     |     |     |     |     |     | pairs and      | is about 4 times | larger        | than | Pix2Struct— |             |
| --- | --- | --- | --- | --- | --- | --- | -------------- | ---------------- | ------------- | ---- | ----------- | ----------- |
|     |     |     |     |     |     |     | it outperforms | our model        | significantly |      | on          | natural im- |
7.RelatedWork
ages(TextCaps)butunderperformsonillustrations(OCR-
Tothebestofourknowledge,nopriorworkhaspretrained VQA).PaLIbenefitsfromusingapipelinewithOCR,ob-
and evaluated a visually-situated language understanding taining higher performance on TextCaps. These methods
modelontasksspanningallfourdomainsofdocuments,il- havenotbeenevaluatedonmoretext-denseinputdomains.
| lustrations,userinterfaces,andnaturalimages.11 |                |     |         |      |        | Webuild    |               |                |               |         |         |                |
| ---------------------------------------------- | -------------- | --- | ------- | ---- | ------ | ---------- | ------------- | -------------- | ------------- | ------- | ------- | -------------- |
|                                                |                |     |         |      |        |            | Illustrations | Models for     | illustrations |         | have    | not been fully |
| on prior                                       | work primarily |     | focused | on a | single | domain and |               |                |               |         |         |                |
|                                                |                |     |         |      |        |            | pretrained    | on large scale | data,         | perhaps | because | such data      |
brieflyhighlightthesimilaritiesaswellasthepointsofde-
|     |     |     |     |     |     |     | isnotreadilyavailable. |     | Somecomponentsofsuchmodels, |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --------------------------- | --- | --- | --- |
parturewithrespecttosuchworkhere.
|     |     |     |     |     |     |     | e.g. T5 | and TaPas (Eisenschlos |     | et al., | 2020) | used in the |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---------------------- | --- | ------- | ----- | ----------- |
Documentunderstanding State-of-the-artmodelsinthis VL-T5andVisionTaPasmodelsof Masryetal.(2022)or
domain are based on a pipeline of an external OCR sys- LATr’sOCRoutputencoder(Bitenetal.,2022)havebeen
tem and a model that combines images and OCR annota- pretrainedondigital-bornorOCR-eddocuments. Ourap-
tions (Appalaraju et al., 2021; Powalski et al., 2021; Xu proach outperforms current SotA models, without relying
et al., 2021), inter alia. Prominent representatives are onotherintermediatestructures.
| LayoutLMv3 | (Huang | et  | al., 2022), | which | uses | a simpli- |                                   |     |     |     |             |     |
| ---------- | ------ | --- | ----------- | ----- | ---- | --------- | --------------------------------- | --- | --- | --- | ----------- | --- |
|            |        |     |             |       |      |           | Modelslearningfrommarkupstructure |     |     |     | MarkupLM(Li |     |
fiedtransformer-basedarchitectureandlossesthatencour-
etal.,2022)andWebformer(Wangetal.,2022b)learnen-
| age patch–OCR |                | alignment. | TILT   | (Powalski |              | et al., 2021) |           |           |            |      |     |             |
| ------------- | -------------- | ---------- | ------ | --------- | ------------ | ------------- | --------- | --------- | ---------- | ---- | --- | ----------- |
|               |                |            |        |           |              |               | coders of | HTML from | web pages. | HTLM |     | (Aghajanyan |
| pretrains     | a text decoder |            | and an | image     | + OCR-output | en-           |           |           |            |      |     |             |
etal.,2022b)andCM3(Aghajanyanetal.,2022a)aregen-
coderfollowedbyintermediatefinetuningonmultipleQA
|     |     |     |     |     |     |     | erative models | of simplified | HTML |     | to enable | zero-shot |
| --- | --- | --- | --- | --- | --- | --- | -------------- | ------------- | ---- | --- | --------- | --------- |
tasks. Pix2StructismorecloselyrelatedtoDonutand
|                            |     |             |      |                        |     |        | prompting     | with text and   | natural | images. | Im2Tex   | (Deng      |
| -------------------------- | --- | ----------- | ---- | ---------------------- | --- | ------ | ------------- | --------------- | ------- | ------- | -------- | ---------- |
| Dessurt (Davis             | et  | al., 2022), | both | image-to-text          |     | models |               |                 |         |         |          |            |
|                            |     |             |      |                        |     |        | et al., 2017) | is conceptually | the     | most    | relevant | in showing |
| withoutOCRatinferencetime; |     |             |      | themaindifferencestems |     |        |               |                 |         |         |          |            |
thatapixel-onlyparsercanbelearnedfromfreely-available
fromourmorepowerfulpretrainingtaskfromgroundtruth
pairsofmarkupandrenders,butdoesn’tfocusontransfer-
| structures | and resolution |     | flexibility | enabling |     | transfer to a |     |     |     |     |     |     |
| ---------- | -------------- | --- | ----------- | -------- | --- | ------------- | --- | --- | --- | --- | --- | --- |
ringthissignaltowiderapplications.
varietyofvisuallanguagedomains.
|                  |     |        |     |            |      |         | Datasets | We have selected | datasets |     | representing | chal- |
| ---------------- | --- | ------ | --- | ---------- | ---- | ------- | -------- | ---------------- | -------- | --- | ------------ | ----- |
| UI understanding |     | Models | in  | this group | have | focused |          |                  |          |     |              |       |
lengesinvisually-situatedlanguageunderstandinginava-
| solely on | the UI | domain | using | pretraining | data | from mo- |          |                  |           |     |           |           |
| --------- | ------ | ------ | ----- | ----------- | ---- | -------- | -------- | ---------------- | --------- | --- | --------- | --------- |
|           |        |        |       |             |      |          | riety of | domains, but our | selection | is  | not aimed | to be ex- |
11Somepriorapproacheshavebeenevaluatedontwodomains. haustive. The DUE benchmark (Borchmann et al., 2021)
8

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
focusesonamorelimiteddomainofvisualdocumentun- Chen, J., Chen, C., Xing, Z., Xu, X., Zhu, L., Li, G.,
derstanding (e.g. excluding natural images and UIs), but and Wang, J. Unblind your apps: Predicting natural-
integrates a more comprehensive set of tasks within the language labels for mobile gui components by deep
documentunderstandingdomain. learning. 2020 IEEE/ACM 42nd International Con-
ference on Software Engineering (ICSE), pp. 322–334,
2020.
References
Aghajanyan, A., Huang, B., Ross, C., Karpukhin, V., Xu, Chen, T., Saxena, S., Li, L., Fleet, D. J., and Hinton, G.
H., Goyal, N., Okhonko, D., Joshi, M., Ghosh, G., Pix2seq:Alanguagemodelingframeworkforobjectde-
Lewis, M., et al. Cm3: A causal masked multimodal tection. arXivpreprintarXiv:2109.10852,2021.
modeloftheinternet. arXivpreprintarXiv:2201.07520,
Chen, T., Saxena, S., Li, L., Lin, T.-Y., Fleet, D. J., and
2022a.
Hinton, G. E. A unified sequence interface for vision
tasks. AdvancesinNeuralInformationProcessingSys-
Aghajanyan, A., Okhonko, D., Lewis, M., Joshi, M., Xu,
tems,35:31333–31346,2022b.
H., Ghosh, G., and Zettlemoyer, L. HTLM: hyper-
textpre-trainingandpromptingoflanguagemodels. In Chen, X., Wang, X., Changpinyo, S., Piergiovanni, A.,
The Tenth International Conference on Learning Rep- Padlewski, P., Salz, D., Goodman, S., Grycner, A.,
resentations, ICLR 2022, Virtual Event, April 25-29, Mustafa, B., Beyer, L., Kolesnikov, A., Puigcerver, J.,
2022, 2022b. URL https://openreview.net/ Ding, N., Rong, K., Akbari, H., Mishra, G., Xue, L.,
forum?id=P-pPW1nxf1r.
Thapliyal,A.,Bradbury,J.,Kuo,W.,Seyedhosseini,M.,
Jia,C.,Ayan,B.K.,Riquelme,C.,Steiner,A.,Angelova,
Appalaraju, S., Jasani, B., Kota, B. U., Xie, Y., and Man-
A.,Zhai,X.,Houlsby,N.,andSoricut,R.Pali:Ajointly-
matha,R. DocFormer: End-to-endTransformerfordoc-
scaledmultilinguallanguage-imagemodel,2022c. URL
umentunderstanding. InProceedingsoftheIEEE/CVF https://arxiv.org/abs/2209.06794.
International Conference on Computer Vision (ICCV),
pp.993–1003,October2021. Davis, B., Morse, B., Price, B., Tensmeyer, C., Wiging-
ton, C., and Morariu, V. End-to-end document recog-
Bai,C.,Zang,X.,Xu,Y.,Sunkara,S.,Rastogi,A.,Chen,J., nitionandunderstandingwithDessurt. InTextinevery-
and Agu¨era y Arcas, B. Uibert: Learning generic mul- thingECCVworkshop,2022.URLhttps://arxiv.
timodal representations for ui understanding. In Zhou, org/abs/2203.16618.
Z.-H. (ed.), Proceedings of the Thirtieth International
Deng, Y., Kanervisto, A., Ling, J., and Rush, A. M.
JointConferenceonArtificialIntelligence,IJCAI-21,pp.
Image-to-markup generation with coarse-to-fine atten-
1705–1712.InternationalJointConferencesonArtificial
tion. InInternationalConferenceonMachineLearning,
Intelligence Organization, 8 2021. doi: 10.24963/ijcai.
2021/235. URL https://doi.org/10.24963/ pp.980–989.PMLR,2017.
ijcai.2021/235. MainTrack.
Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K.
BERT: Pre-training of deep bidirectional transformers
Biten,A.F.,Litman,R.,Xie,Y.,Appalaraju,S.,andMan-
forlanguageunderstanding. InProceedingsofthe2019
matha,R. Latr:Layout-awaretransformerforscene-text
Conference of the North American Chapter of the As-
vqa. In Proceedings of the IEEE/CVF Conference on
sociation for Computational Linguistics: Human Lan-
Computer Vision and Pattern Recognition, pp. 16548–
guageTechnologies,Volume1(LongandShortPapers),
16558,2022.
pp.4171–4186,Minneapolis,Minnesota,June2019.As-
sociationforComputationalLinguistics. doi: 10.18653/
Borchmann, Ł., Pietruszka, M., Stanislawek, T., Ju-
v1/N19-1423. URL https://aclanthology.
rkiewicz,D.,Turski,M.,Szyndler,K.,andGralin´ski,F.
org/N19-1423.
Due: End-to-end document understanding benchmark.
In Thirty-fifth Conference on Neural Information Pro- Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn,
cessingSystemsDatasetsandBenchmarksTrack(Round
D., Zhai, X., Unterthiner, T., Dehghani, M., Minderer,
2),2021.
M., Heigold, G., Gelly, S., Uszkoreit, J., and Houlsby,
N. An image is worth 16x16 words: Transformers for
Chen, C., Anjum, S., and Gurari, D. Grounding answers
imagerecognitionatscale. InICLR,2021.
for visual questions asked by visually impaired people.
In Proceedings of the IEEE/CVF Conference on Com- Eisenschlos, J., Krichene, S., and Mu¨ller, T. Un-
puterVisionandPatternRecognition,pp.19098–19107, derstanding tables with intermediate pre-training.
2022a. In Findings of the Association for Computational
9

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Linguistics: EMNLP 2020, pp. 281–296, Online, tational Linguistics. doi: 10.18653/v1/2021.acl-long.
November 2020. Association for Computational Lin- 493. URLhttps://aclanthology.org/2021.
acl-long.493.
| guistics. | doi:                           | 10.18653/v1/2020.findings-emnlp.27. |     |     |     |     |     |     |     |     |     |     |
| --------- | ------------------------------ | ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| URL       | https://aclanthology.org/2020. |                                     |     |     |     |     |     |     |     |     |     |     |
findings-emnlp.27. Li,G.andLi,Y. Spotlight:MobileUIunderstandingusing
|            |           |               |     |     |        |         | vision-language |     | models     | with a      | focus. | In The Eleventh  |
| ---------- | --------- | ------------- | --- | --- | ------ | ------- | --------------- | --- | ---------- | ----------- | ------ | ---------------- |
| Goyal, Y., | Khot, T., | Summers-Stay, |     | D., | Batra, | D., and |                 |     |            |             |        |                  |
|            |           |               |     |     |        |         | International   |     | Conference | on Learning |        | Representations, |
Parikh, D. Making the v in vqa matter: Elevating the 2023. URL https://openreview.net/forum?
role of image understanding in visual question answer- id=9yE2xEj0BH7.
ing. InProceedingsoftheIEEEconferenceoncomputer
visionandpatternrecognition,pp.6904–6913,2017. Li, J., Xu, Y., Cui, L., and Wei, F. MarkupLM: Pre-
|                  |     |       |         |          |                |          | training | of text        | and markup | language       |     | for visually rich |
| ---------------- | --- | ----- | ------- | -------- | -------------- | -------- | -------- | -------------- | ---------- | -------------- | --- | ----------------- |
| He, Z., Sunkara, | S., | Zang, | X., Xu, | Y., Liu, | L.,            | Wichers, |          |                |            |                |     |                   |
|                  |     |       |         |          |                |          | document | understanding. |            | In Proceedings |     | of the 60th       |
| N., Schubiner,   | G., | Lee,  | R., and | Chen,    | J. Actionbert: |          |          |                |            |                |     |                   |
|                  |     |       |         |          |                |          | Annual   | Meeting        | of the     | Association    | for | Computational     |
Leveraging user actions for semantic understanding of Linguistics (Volume 1: Long Papers), pp. 6078–6087,
| user interfaces. |     | In 35th | AAAI Conference |     | on  | Artificial |         |          |     |                   |     |            |
| ---------------- | --- | ------- | --------------- | --- | --- | ---------- | ------- | -------- | --- | ----------------- | --- | ---------- |
|                  |     |         |                 |     |     |            | Dublin, | Ireland, | May | 2022. Association |     | for Compu- |
Intelligence,AAAI2021,35thAAAIConferenceonAr-
|     |     |     |     |     |     |     | tational | Linguistics. |     | doi: 10.18653/v1/2022.acl-long. |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------ | --- | ------------------------------- | --- | --- |
tificial Intelligence, AAAI 2021, pp. 5931–5938. Asso- URLhttps://aclanthology.org/2022.
420.
| ciation | for the Advancement |     | of  | Artificial | Intelligence, |     |     |     |     |     |     |     |
| ------- | ------------------- | --- | --- | ---------- | ------------- | --- | --- | --- | --- | --- | --- | --- |
acl-long.420.
| 2021. Publisher |     | Copyright: | Copyright |     | © 2021, | Asso- |     |     |     |     |     |     |
| --------------- | --- | ---------- | --------- | --- | ------- | ----- | --- | --- | --- | --- | --- | --- |
ciation for the Advancement of Artificial Intelligence Li, Y., He, J., Zhou, X., Zhang, Y., and Baldridge, J.
(www.aaai.org).Allrightsreserved.;35thAAAIConfer-
MappingnaturallanguageinstructionstomobileUIac-
enceonArtificialIntelligence,AAAI2021;Conference tion sequences. In Proceedings of the 58th Annual
date: 02-02-2021Through09-02-2021. Meeting of the Association for Computational Linguis-
|     |     |     |     |     |     |     | tics, pp. | 8198–8210, |     | Online, July | 2020a. | Association |
| --- | --- | --- | --- | --- | --- | --- | --------- | ---------- | --- | ------------ | ------ | ----------- |
Huang,Y.,Lv,T.,Cui,L.,Lu,Y.,andWei,F.LayoutLMv3:
|     |     |     |     |     |     |     | for Computational |     | Linguistics. |     | doi: 10.18653/v1/2020. |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ------------ | --- | ---------------------- | --- |
Pre-trainingfordocumentaiwithunifiedtextandimage
https://www.aclweb.org/
|          |                                        |     |     |     |     |     | acl-main.729. |     | URL |     |     |     |
| -------- | -------------------------------------- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- |
| masking. | InProceedingsofthe30thACMInternational |     |     |     |     |     |               |     |     |     |     |     |
anthology/2020.acl-main.729.
ConferenceonMultimedia,2022.
|     |     |     |     |     |     |     | Li,Y.,Li,G.,He,L.,Zheng,J.,Li,H.,andGuan,Z. |     |     |     |     | Wid- |
| --- | --- | --- | --- | --- | --- | --- | ------------------------------------------- | --- | --- | --- | --- | ---- |
Kembhavi,A.,Salvato,M.,Kolve,E.,Seo,M.,Hajishirzi,
H.,andFarhadi,A. Adiagramisworthadozenimages. get captioning: Generating natural language descrip-
|             |            |     |             |     |         |          | tionformobileuserinterfaceelements. |      |            |              |     | InProceedings   |
| ----------- | ---------- | --- | ----------- | --- | ------- | -------- | ----------------------------------- | ---- | ---------- | ------------ | --- | --------------- |
| In European | conference |     | on computer |     | vision, | pp. 235– |                                     |      |            |              |     |                 |
|             |            |     |             |     |         |          | of the                              | 2020 | Conference | on Empirical |     | Methods in Nat- |
251.Springer,2016.
|     |     |     |     |     |     |     | ural Language |     | Processing | (EMNLP), |     | pp. 5495–5510, |
| --- | --- | --- | --- | --- | --- | --- | ------------- | --- | ---------- | -------- | --- | -------------- |
Kim,G.,Hong,T.,Yim,M.,Park,J.,Yim,J.,Hwang,W., Online, November 2020b. Association for Computa-
| Yun, S., | Han, D., | and Park, | S.  | Donut: | Document | un- |        |              |      |                              |     |     |
| -------- | -------- | --------- | --- | ------ | -------- | --- | ------ | ------------ | ---- | ---------------------------- | --- | --- |
|          |          |           |     |        |          |     | tional | Linguistics. | doi: | 10.18653/v1/2020.emnlp-main. |     |     |
derstandingtransformerwithoutOCR. InECCV,2022. 443. URLhttps://aclanthology.org/2020.
| URLhttps://arxiv.org/abs/2111.15664. |           |               |                    |     |                  |         | emnlp-main.443. |     |           |                |     |                 |
| ------------------------------------ | --------- | ------------- | ------------------ | --- | ---------------- | ------- | --------------- | --- | --------- | -------------- | --- | --------------- |
| Lewis, M.,                           | Liu, Y.,  | Goyal,        | N., Ghazvininejad, |     |                  | M., Mo- |                 |     |           |                |     |                 |
|                                      |           |               |                    |     |                  |         | Li, Y., Li,     | G., | Zhou, X., | Dehghani,      | M., | and Gritsenko,  |
| hamed,                               | A., Levy, | O., Stoyanov, |                    | V., | and Zettlemoyer, |         |                 |     |           |                |     |                 |
|                                      |           |               |                    |     |                  |         | A. Vut:         |     | Versatile | ui transformer |     | for multi-modal |
L. BART:Denoisingsequence-to-sequencepre-training multi-task user interface modeling. arXiv preprint
| for natural | language | generation, |     | translation, |     | and com- |     |     |     |     |     |     |
| ----------- | -------- | ----------- | --- | ------------ | --- | -------- | --- | --- | --- | --- | --- | --- |
arXiv:2112.05692,2021b.
| prehension. | In Proceedings |     | of  | the 58th | Annual | Meet- |     |     |     |     |     |     |
| ----------- | -------------- | --- | --- | -------- | ------ | ----- | --- | --- | --- | --- | --- | --- |
ingoftheAssociationforComputationalLinguistics,pp. Liu,T.F.,Craft,M.,Situ,J.,Yumer,E.,Mech,R.,andKu-
7871–7880,July2020.doi:10.18653/v1/2020.acl-main. mar,R.Learningdesignsemanticsformobileapps.Pro-
703. URLhttps://aclanthology.org/2020. ceedings of the 31st Annual ACM Symposium on User
| acl-main.703. |          |           |     |        |     |            | InterfaceSoftwareandTechnology,2018. |          |        |         |            |               |
| ------------- | -------- | --------- | --- | ------ | --- | ---------- | ------------------------------------ | -------- | ------ | ------- | ---------- | ------------- |
| Li, C., Bi,   | B., Yan, | M., Wang, | W., | Huang, | S., | Huang, F., |                                      |          |        |         |            |               |
|               |          |           |     |        |     |            | Liu, Y.,                             | Ott, M., | Goyal, | N., Du, | J., Joshi, | M., Chen, D., |
andSi,L.StructuralLM:Structuralpre-trainingforform
|     |     |     |     |     |     |     | Levy, | O., Lewis, | M., | Zettlemoyer, | L., | and Stoyanov, |
| --- | --- | --- | --- | --- | --- | --- | ----- | ---------- | --- | ------------ | --- | ------------- |
understanding. InProceedingsofthe59thAnnualMeet- V. Roberta: A robustly optimized bert pretraining ap-
ingoftheAssociationforComputationalLinguisticsand
|     |     |     |     |     |     |     | proach. | arXivpreprintarXiv:1907.11692,2019. |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | ----------------------------------- | --- | --- | --- | --- |
the11thInternationalJointConferenceonNaturalLan-
guage Processing (Volume 1: Long Papers), pp. 6309– Masry, A., Long, D., Tan, J. Q., Joty, S., and
6318, Online, August 2021a. Association for Compu- Hoque, E. ChartQA: A benchmark for question
10

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
answering about charts with visual and logical rea- P18-1238. URL https://aclanthology.org/
soning. In Findings of the Association for Com- P18-1238.
putational Linguistics: ACL 2022, pp. 2263–2279,
Shazeer, N. and Stern, M. Adafactor: Adaptive learning
Dublin, Ireland, May 2022. Association for Computa-
rateswithsublinearmemorycost. InInternationalCon-
tional Linguistics. doi: 10.18653/v1/2022.findings-acl.
ference on Machine Learning, pp. 4596–4604. PMLR,
177. URLhttps://aclanthology.org/2022.
2018.
findings-acl.177.
Sidorov,O.,Hu,R.,Rohrbach,M.,andSingh,A.Textcaps:
Mathew, M., Karatzas, D., and Jawahar, C. Docvqa: A
a dataset for image captioningwith reading comprehen-
dataset for vqa on document images. In Proceedings
sion. In European Conference on Computer Vision,
of the IEEE/CVF winter conference on applications of
2020.
computervision,pp.2200–2209,2021.
Singh, A., Natarajan, V., Shah, M., Jiang, Y., Chen, X.,
Mathew,M.,Bagal,V.,Tito,R.,Karatzas,D.,Valveny,E.,
Batra, D., Parikh, D., and Rohrbach, M. Towards vqa
andJawahar, C. Infographicvqa. InProceedingsofthe
modelsthatcanread. InProceedingsoftheIEEE/CVF
IEEE/CVF Winter Conference on Applications of Com-
conferenceoncomputervisionandpatternrecognition,
puterVision,pp.1697–1706,2022.
pp.8317–8326,2019.
Mishra,A.,Shekhar,S.,Singh,A.K.,andChakraborty,A.
Tang, Z., Yang, Z., Wang, G., Fang, Y., Liu, Y., Zhu,
Ocr-vqa: Visual question answering by reading text in
C., Zeng, M., Zhang, C., and Bansal, M. Unifying vi-
images. In 2019 international conference on document
sion,text,andlayoutforuniversaldocumentprocessing.
analysis and recognition (ICDAR), pp. 947–952. IEEE,
arXivpreprintarXiv:2212.02623,2022.
2019.
Touvron,H.,Vedaldi,A.,Douze,M.,andJegou,H. Fixing
Powalski, R., Borchmann, Ł., Jurkiewicz, D., Dwojak, T.,
the train-test resolution discrepancy. In Wallach, H.,
Pietruszka, M., and Pałka, G. Going full-tilt boogie on
Larochelle, H., Beygelzimer, A., d'Alche´-Buc, F., Fox,
document understanding with text-image-layout trans-
E.,andGarnett,R.(eds.),AdvancesinNeuralInforma-
former. InInternationalConferenceonDocumentAnal-
tionProcessingSystems,volume32.CurranAssociates,
ysisandRecognition,pp.732–747.Springer,2021.
Inc., 2019. URL https://proceedings.
Press,O.,Smith,N.,andLewis,M. Trainshort,testlong: neurips.cc/paper/2019/file/
Attentionwithlinearbiasesenablesinputlengthextrap- d03a857a23b5285736c4d55e0bb067c8-Paper.
olation. In International Conference on Learning Rep- pdf.
resentations, 2022. URL https://openreview.
Wang, B., Li, G., Zhou, X., Chen, Z., Grossman, T.,
net/forum?id=R8sQPpGCv0.
and Li, Y. Screen2words: Automatic mobile ui sum-
Radford, A., Narasimhan, K., Salimans, T., Sutskever, I., marization with multimodal learning. In The 34th
et al. Improving language understanding by generative Annual ACM Symposium on User Interface Software
pre-training. OpenAI,2018. and Technology, UIST ’21, pp. 498–510, New York,
NY, USA, 2021a. Association for Computing Machin-
Raffel, C., Shazeer, N., Roberts, A., Lee, K., Narang, S.,
ery. ISBN 9781450386357. doi: 10.1145/3472749.
Matena, M., Zhou, Y., Li, W., and Liu, P. J. Explor-
3474765. URL https://doi.org/10.1145/
ing the limits of transfer learning with a unified text-
3472749.3474765.
to-text transformer. Journal of Machine Learning Re-
search, 21(140):1–67, 2020. URL http://jmlr. Wang, J., Tang, J., andLuo, J. Multimodalattentionwith
org/papers/v21/20-074.html. imagetextspatialrelationshipforocr-basedimagecap-
tioning. In Proceedings of the 28th ACM International
Rust, P., Lotz, J. F., Bugliarello, E., Salesky, E.,
ConferenceonMultimedia,pp.4337–4345,2020.
de Lhoneux, M., and Elliott, D. Language modelling
withpixels. arXivpreprintarXiv:2207.06991,2022. Wang, J., Yang, Z., Hu, X., Li, L., Lin, K., Gan, Z., Liu,
Z., Liu, C., and Wang, L. Git: A generative image-to-
Sharma, P., Ding, N., Goodman, S., andSoricut, R. Con-
texttransformerforvisionandlanguage. arXivpreprint
ceptualcaptions:Acleaned,hypernymed,imagealt-text
arXiv:2205.14100,2022a.
dataset for automatic image captioning. In Proceed-
ings of the 56th Annual Meeting of the Association for Wang, Q., Fang, Y., Ravula, A., Feng, F., Quan, X., and
ComputationalLinguistics(Volume1:LongPapers),pp. Liu,D.Webformer:Theweb-pagetransformerforstruc-
2556–2565, Melbourne, Australia, July 2018. Associa- tureinformationextraction. InProceedingsoftheACM
tion for Computational Linguistics. doi: 10.18653/v1/ WebConference2022,pp.3124–3133,2022b.
11

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Wang,Z.,Yu,J.,Yu,A.W.,Dai,Z.,Tsvetkov,Y.,andCao,
Y. Simvlm: Simple visual language model pretraining
withweaksupervision. CoRR,abs/2108.10904, 2021b.
URLhttps://arxiv.org/abs/2108.10904.
Wei, J., Tay, Y., Bommasani, R., Raffel, C., Zoph, B.,
Borgeaud,S.,Yogatama,D.,Bosma,M.,Zhou,D.,Met-
zler,D.,Chi,E.H.,Hashimoto,T.,Vinyals,O.,Liang,P.,
Dean,J.,andFedus,W. Emergentabilitiesoflargelan-
guage models. Transactions on Machine Learning Re-
search, 2022. URL https://openreview.net/
forum?id=yzkSU5zdwD. SurveyCertification.
Wu, J., Zhang, X., Nichols, J., and Bigham, J. P. Screen
parsing:TowardsreverseengineeringofUImodelsfrom
screenshots. In The 34th Annual ACM Symposium on
User Interface Software and Technology, pp. 470–483,
2021.
Xu, Y., Xu, Y., Lv, T., Cui, L., Wei, F., Wang, G., Lu, Y.,
Florencio,D.,Zhang,C.,Che,W.,Zhang,M.,andZhou,
L. Layoutlmv2: Multi-modal pre-training for visually-
richdocumentunderstanding.InProceedingsofthe59th
Annual Meeting of the Association for Computational
Linguistics(ACL)2021,2021.
Yang,Z.,Lu,Y.,Wang,J.,Yin,X.,Florencio,D.,Wang,L.,
Zhang,C.,Zhang,L.,andLuo,J. Tap: Text-awarepre-
trainingfortext-vqaandtext-caption. InProceedingsof
the IEEE/CVF conference on computer vision and pat-
ternrecognition,pp.8751–8761,2021.
Zhang,X.,deGreef,L.,Swearngin,A.,White,S.,Murray,
K., Yu, L., Shan, Q., Nichols, J., Wu, J., Fleizach, C.,
et al. Screen recognition: Creating accessibility meta-
dataformobileapplicationsfrompixels. InProceedings
ofthe2021CHIConferenceonHumanFactorsinCom-
putingSystems,pp.1–15,2021.
Zhu, Y., Kiros, R., Zemel, R. S., Salakhutdinov, R., Ur-
tasun, R., Torralba, A., and Fidler, S. Aligning books
and movies: Towards story-like visual explanations by
watchingmoviesandreadingbooks.2015IEEEInterna-
tional Conference on Computer Vision (ICCV), pp. 19–
27,2015.
12

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Effectivenumberofpixels
215 216 217 218 219 220 221 222
6600
4400
2200
128 256 512 1024 2048 4096 8192 16384
Inputsequencelength
)%(SLNA
Effectivenumberofpixels
215 216 217 218 219 220
330000
225500
220000
115500
Pix2Struct-base 110000
Donut
ViTpretraining 5500
ViTfinetuning
128 256 512 1024 2048 4096
Inputsequencelength
dnocesrepselpmaxE
Pix2Struct-base
Pix2Struct-large
Figure 5: Overview of the impact of resolution on the DocVQA task. Note that the bottom axis only applies to
Pix2Struct. Pix2Structisalsotheonlymodelthatadaptstovariousresolutionsseamlessly,withoutanyretraining
orpost-hocparametercreation. (Left)InbothDonutandPix2Struct, weshowclearbenefitsfromuselargerresolu-
tions. (Right)Inferencespeedmeasuredbyauto-regressivedecoding(maxdecodinglengthof32tokens)onthevalidation
setofDocVQAusingav3-8CloudTPU.
A.Resolutioninvisually-situatedlanguage
understandingtasks
Previousmethodsrescaleinputimagestofixedresolutions,
which can introduce severe aspect ratio distortions for in-
putssuchaswebpagesanddocuments. Incontrast,wepre-
ventaspectratiodistortionbyrescalinginputimagesupor
downsuchthatweextractthemaximalnumberofpatches
thatfitwithinthegivensequencelength(Figure2).
Figure5givesanoverviewoftheimportanceofinputres-
olutionsinvisually-situatedlanguageunderstandingtasks.
Though Pix2Struct is more efficient at making use of
theinputresolution,bothPix2StructandDonutrequire
highresolutionstoperformwellonDocVQA(notethelog
scale). Forexample,weonlyseesignificantlydiminishing
returnsafterabout1Mpixels(4096patchesof16×16pix-
elsforPix2Structand1024×1024forfixed-resolution
models). However,ViTmodelstypicallypretrainwithres-
olutionsof224×224andfinetunewithupto512×512.
Thisisasubtlebutcriticaldetailthatmakesusingstandard
ViToutoftheboxsuboptimal.
OntherightofFigure5,wealsopresentexampleinference
speedsonav3-8CloudTPUwhenperforminginferenceon
DocVQA.Atfullresolution(4096sequencelengthor1M
pixels),thebasemodelprocesses62documentspersecond,
andthelargemodelprocesses20documentspersecond.
13

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
|        |      | Chart |     |      | OCR  | Ref | Widget | Screen2 | Text | Doc   | Info |
| ------ | ---- | ----- | --- | ---- | ---- | --- | ------ | ------- | ---- | ----- | ---- |
| Method |      |       |     | AI2D |      |     |        |         |      |       |      |
|        |      | QA    |     |      | VQA  | Exp | Cap    | Words   | Caps | VQA   | VQA  |
|        | TILT |       | -   | -    | -    | -   | -      | -       | -    | 87.1∗ | -    |
|        | VUT  |       | -   | -    | -    | -   | 94.8   | 64.3    | -    | -     | -    |
|        | TAP  |       | -   | -    | -    | -   | -      | -       | 99.5 | -     | -    |
|        | LATr |       | -   | -    | 67.5 | -   | -      | -       | -    | -     | -    |
|        | PLC  |       | -   | -    | -    | -   | 97.0   | -       | -    | -     | -    |
denilepiP
|     | T5+2D+U     |      | -   | -    | -     | -    | -   | -   | -     | 81.0 | 46.1 |
| --- | ----------- | ---- | --- | ---- | ----- | ---- | --- | --- | ----- | ---- | ---- |
|     | RoBERTa     |      | -   | -    | -     | -    | -   | -   | -     | 69.5 | -    |
|     | LayoutLMv3  |      | -   | -    | -     | -    | -   | -   | -     | 83.4 | -    |
|     | DQA-NET     |      | -   | 38.5 | -     | -    | -   | -   | -     | -    | -    |
|     | UIBert      |      | -   | -    | -     | 90.8 | -   | -   | -     | -    | -    |
|     | M4C         |      | -   | -    | 63.9  | -    | -   | -   | 81    | -    | 14.7 |
|     | VisionTaPas | 45.5 |     | -    | -     | -    | -   | -   | -     | -    | -    |
|     | PaLI        |      | -   | -    | -     | -    | -   | -   | 160.4 | -    | -    |
|     | UDOP        |      | -   | -    | -     | -    | -   | -   | -     | 84.7 | 47.4 |
|     | GIT2        |      | -   | -    | 70.3∗ | -    | -   | -   | 145.0 | -    | -    |
ylnolexiP
|     | Donut | 41.8 |     | 30.8 | 66.0 | -   | 127.4 | 56.4 | 74.4 | 67.5 | 11.6 |
| --- | ----- | ---- | --- | ---- | ---- | --- | ----- | ---- | ---- | ---- | ---- |
Pix2Struct-Base 56.0 40.9 69.4 92.2 133.1 107.0 88.0 72.1 38.2
Pix2Struct-Large 58.6 42.1 71.3 94.2 136.7 109.4 95.5 76.6 40.0
Amongstsingle-tasksingle-modelmethods,Pix2Structachievesstate-of-the-artresultson6outof9bench-
Table3:
marksspanning4domains. *indicatesthatthemethodusedadditionallabeleddatafromothertasksandarenotdirectly
comparable to single task methods. VisionTaPas uses a table extraction tool. DQA-NET uses diagram processing tools
for detecting arrows, blobs, etc in addition to standard OCR. UI Bert and VUT use Android view hierarchies. All other
non-imagemethodsusestandardOCR.
| B.FullResults |     |     |     |     |     | C.FinetuningDatasetDetails |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- |
Table3reportsfullresultsforpipelineandpixel-onlymeth- Table 4 show the datasets in our benchmark for visually-
ods. Forfaircomparisonandeaseofexperimentation, we situatedlanguageunderstanding.
focusonsingle-modelandsingle-taskbaselinestrainedon
| standard | splits. Several (per-task)        | SotA | (Li    | et al., 2021b; |      |     |     |     |     |     |     |
| -------- | --------------------------------- | ---- | ------ | -------------- | ---- | --- | --- | --- | --- | --- | --- |
| Masry    | et al., 2022) use domain-specific |      | inputs | (e.g.          | view |     |     |     |     |     |     |
hierarchiesforUIsorgolddatatablesforcharts)makingit
difficulttoapplythemtootherdomains.
|     | Dataset | Domain        |     | Description        |     |     |     |     |     |     |     |
| --- | ------- | ------------- | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- |
|     | OCR-VQA | Illustrations |     | VQAoverbookcovers. |     |     |     |     |     |     |     |
ChartQA Illustrations VQAovercharts(visualizationoftabulardata)
|     | AI2D             | Illustrations |     | VQAoversciencediagrams                         |     |     |     |     |     |     |     |
| --- | ---------------- | ------------- | --- | ---------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
|     | RefExp           | UIs           |     | DetectUIcomponentmatchinganaturallanguagequery |     |     |     |     |     |     |     |
|     | WidgetCaptioning | UIs           |     | CaptioningaUIcomponentonascreen                |     |     |     |     |     |     |     |
|     | Screen2Words     | UIs           |     | CaptioningaUIscreentodescribefunctionality     |     |     |     |     |     |     |     |
TextCaps Naturalimages Captioningofnaturalimagescontainingtext
|     | DocVQA          | Documents |     | VQAoverscanneddocuments.     |     |     |     |     |     |     |     |
| --- | --------------- | --------- | --- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- |
|     | InfographicsVQA | Documents |     | VQAoverhigh-resinfographics. |     |     |     |     |     |     |     |
Table4: Summaryourproposeddiversebenchmarkforvisually-situatedlanguageunderstanding
14

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
|     |     |     |     |     |     |     | Base |     |     | Large |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | ----- | --- | --- |
Dataset
|     |     |                |     |     | SeqLen |         | Batch                | Steps | SeqLen | Batch    | Steps |     |
| --- | --- | -------------- | --- | --- | ------ | ------- | -------------------- | ----- | ------ | -------- | ----- | --- |
|     |     | DocVQA         |     |     |        | 4096    | 256                  | 10000 |        | 3072 128 | 10000 |     |
|     |     | InfographicVQA |     |     |        | 6144    | 64                   | 10000 |        | 3072 128 | 10000 |     |
|     |     | AI2D           |     |     |        | 4096    | 32                   | 5000  |        | 3072 32  | 5000  |     |
|     |     | ChartQA        |     |     |        | 4096    | 256                  | 10000 |        | 3072 128 | 10000 |     |
|     |     | OCR-VQA        |     |     |        | 4096    | 256                  | 10000 |        | 3072 128 | 10000 |     |
|     |     | RefExp         |     |     |        | 4096    | 256                  | 10000 |        | 3072 128 | 10000 |     |
|     |     | Screen2Words   |     |     |        | 4096    | 32                   | 10000 |        | 3072 32  | 10000 |     |
|     |     | WidgetCap.     |     |     |        | 4096    | 256                  | 5000  |        | 3072 128 | 5000  |     |
|     |     | TextCaps       |     |     |        | 4096    | 256                  | 5000  |        | 3072 128 | 5000  |     |
|     |     |                |     |     |        | Table5: | Modelhyperparameters |       |        |          |       |     |
D.Hyperparameters
|     |     |     |     |     |     |     |     | mance. | Figure | 6 shows an | example of rendered | text from |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ------ | ---------- | ------------------- | --------- |
theBooksCorpuswithits“parse”.
Thebaseandlargemodelsarefinetunedwithaninputse-
| quence | length of | 4096 | and 3072 | respectively, |     | except | the |     |     |     |     |     |
| ------ | --------- | ---- | -------- | ------------- | --- | ------ | --- | --- | --- | --- | --- | --- |
F.PretrainingData
| base model | on  | InfographicVQA |     | which |     | benefits | from | a   |     |     |     |     |
| ---------- | --- | -------------- | --- | ----- | --- | -------- | ---- | --- | --- | --- | --- | --- |
longersequencelengthof6144.Wecannotusealongerse-
|     |     |     |     |     |     |     |     | The pretraining |     | data is constructed | from URLs | in the C4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --- | ------------------- | --------- | --------- |
quencelengthforthelargevariantduetoTPU/GPUmem-
|     |     |     |     |     |     |     |     | corpus. | Wecollect80M(aboutonethirdofthetotalnum- |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | ---------------------------------------- | --- | --- | --- |
oryconstraints. Wefinetunefor5000or10000stepswith ber of documents) pairs of screenshots paired with their
| a batch                                     | size of | 32, 128, | or 256, | with | hyperparameter |     | tun-   |             |     |                                    |     |     |
| ------------------------------------------- | ------- | -------- | ------- | ---- | -------------- | --- | ------ | ----------- | --- | ---------------------------------- | --- | --- |
|                                             |         |          |         |      |                |     |        | HTMLsource. |     | Thescreenshotshaveawidthof1024pix- |     |     |
| ingandearlystoppingbasedonthevalidationset. |         |          |         |      |                |     | Table5 |             |     |                                    |     |     |
els,andtheheightoftheimageisfittothecontentheight.
containshyperparametervaluesforalltasks.
Thefiguresbelowshowscreenshotsofourpretrainingdata
alongwithground-truthandpredictedparses.
E.WarmupStageData
| For the   | warmup          | stage, | we  | create  | images     | of text | snip- |     |     |     |     |     |
| --------- | --------------- | ------ | --- | ------- | ---------- | ------- | ----- | --- | --- | --- | --- | --- |
| pets from | the BooksCorpus |        |     | (Zhu et | al., 2015) | with    | ran-  |     |     |     |     |     |
domcolors(uniformlysampledfromallpossibleRGBval-
| ues), fonts | (uniformly      |             | sampled    | from       | all possible  |         | Google  |     |     |     |     |     |
| ----------- | --------------- | ----------- | ---------- | ---------- | ------------- | ------- | ------- | --- | --- | --- | --- | --- |
| Fonts 12),  | and font        | sizes       | (uniformly |            | sampled       | from    | 12pt    | to  |     |     |     |     |
| 36pt) on    | a white         | background. |            | The        | text snippets | are     | up      | to  |     |     |     |     |
| 128 bytes   | long.           | The width   | of         | the images |               | are 640 | pixels, |     |     |     |     |     |
| and the     | text is wrapped |             | of it      | exceeds    | the width     | of      | the im- |     |     |     |     |     |
| age. The    | height          | of the      | image      | is fit     | to the        | content | height. |     |     |     |     |     |
| The text    | is unmasked     |             | as this    | stage      | is intended   | purely  | as      | a   |     |     |     |     |
learning-to-readtask.
| Exposing       | the model | to              | a short | “warmup”    |            | stage      | of sim- |     |     |     |     |     |
| -------------- | --------- | --------------- | ------- | ----------- | ---------- | ---------- | ------- | --- | --- | --- | --- | --- |
| ply learning   | to        | read, results   |         | in a strong | curriculum |            | learn-  |     |     |     |     |     |
| ing effect     | where     | (1) pretraining |         | is          | more       | stable and | con-    |     |     |     |     |     |
| verges faster, | and       | (2) we          | observe | better      | finetuning |            | perfor- |     |     |     |     |     |
12https://developers.google.com/fonts
|     |     |     |          |     |                                                 |     |     | The         | elves, | it seemed, | were        |     |
| --- | --- | --- | -------- | --- | ----------------------------------------------- | --- | --- | ----------- | ------ | ---------- | ----------- | --- |
|     |     |     |          |     |                                                 |     |     | → possessed |        | of some    | mysterious  |     |
|     |     |     |          |     |                                                 |     |     | power       | over   | the arts;  | without eve |     |
|     |     |     | Figure6: |     | Exampleofinput-outputpairsduringthewarmupstage. |     |     |             |        |            |             |     |
15

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Ground-truthParse
| <<<<CrossFit |     | Thunderhawk | | Rio | Rancho> |     |     |
| ------------ | --- | ----------- | ----- | ------- | --- | --- |
<dedicated to promote healthy kids and teens in Rio Rancho, NM>>
<<Home> <About> <Schedule> <Media> <Blog> <Contact Us> <Free Class>>>
<<Drop-ins>
|     | <Bring your | child in | for a drop-in |     | to get a | WOD in!>> |
| --- | ----------- | -------- | ------------- | --- | -------- | --------- |
<<<If you are visiting from out of town or traveling for club sports,
make sure your child’s routine is not disrupted. Bring them in for
|     | a drop     | in to get a      | WOD in!>     |     |             |     |
| --- | ---------- | ---------------- | ------------ | --- | ----------- | --- |
|     | <<1-day    | CrossFit Athlete | $15>         |     |             |     |
|     | <1-day     | Competitor       | $25>>>       |     |             |     |
|     | <<Become   | A Member>        |              |     |             |     |
|     | <We’d love | to meet          | you and show | you | around.>>>> |     |
PredictedParse
<<<<img_src=thunderhawk-logo-white img_alt=Thunderhawk Sports & Fitness>
|     | <Thunderhawk | Sports | & Fitness>> |     |     |     |
| --- | ------------ | ------ | ----------- | --- | --- | --- |
<<Home> <About> <Programs> <Team> <Blog> <Contact Us> <Get Started>>>
<<<Drop-Ins>
|     | <Bring | your child in | for a drop-in |     | to get | a workout>> |
| --- | ------ | ------------- | ------------- | --- | ------ | ----------- |
<<<If you are visiting from out of town or traveling for club sports,
make sure your child’s routine is not disrupted. Bring them to our
|     | drop-in | for a full | session!> | <<1:1 | drop-in | for |
| --- | ------- | ---------- | --------- | ----- | ------- | --- |
16

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Ground-truthParse
| <, I tried | something | Valentine’s | themed. | If you’d like | to help |
| ---------- | --------- | ----------- | ------- | ------------- | ------- |
raise money for fighting children’s cancer you can follow the link right
above and help out, too. As inspiration for this semi-homemade recipe,
I looked at the two recipes on the bag of sweet dough, I got an idea and
| today I’m | going to | share with | you how that | worked out. |     |
| --------- | -------- | ---------- | ------------ | ----------- | --- |
\xa0 I got the bag of Sweet Dough using a coupon for a free product
that was sent to my by Rhodes BakeNServ in exchange for testing out
their products and sharing the results with all of you; no other form of
| compensation | was received.> |     |     |     |     |
| ------------ | -------------- | --- | --- | --- | --- |
PredictedParse
| <, I tried | something | Valentine’s | themed. | If you’d like | to help |
| ---------- | --------- | ----------- | ------- | ------------- | ------- |
out, I think you’d go right ahead and do a post. Click on the link right
above and help out, too. As inspiration for this semi-homemade recipe,
I’ve shared up two recipes on the bag of sweet dough. I got an idea and
| today I’m | going to | share with | you the second | one. |     |
| --------- | -------- | ---------- | -------------- | ---- | --- |
Thank you for any of the amazing baking ideas plus this free product
that was sent to my by Rhodes BakeNServ in exchange for testing.
| I’m really | excited | and sharing | this recipe | with all | of you |
| ---------- | ------- | ----------- | ----------- | -------- | ------ |
17

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Ground-truthParse
| <<<100%         | FEMALE          | 100%     | UV PROTECTION | SINCE        | 1999>   |             |
| --------------- | --------------- | -------- | ------------- | ------------ | ------- | ----------- |
| <FAST           | FREE SHIPPING>> |          |               |              |         |             |
| <img_alt=Velvet |                 | Eyewear> |               |              |         |             |
| <<<<Fringe      | Benefits>       |          |               |              |         |             |
| <<Posted        | by>             | <Lindsay |               | Sperin> <on> | <August | 19, 2016>>> |
<<img_src=img>
| <Fall | is undeniably |     | the          | best season | for | fashion |
| ----- | ------------- | --- | ------------ | ----------- | --- | ------- |
| for   | a multitude   |     | of reasons.> |             |     |         |
<img_src=img>>>
<<NEWS>
| <<Polarized     |     | vs.         | UV Protection    | - What’s    | The | Difference?> |
| --------------- | --- | ----------- | ---------------- | ----------- | --- | ------------ |
| <What’s         | Hot | in          | The Hamptons>>>> |             |     |              |
| <<img_src=en-us |     | img_alt=en> |                  | <English>>> |     |              |
PredictedParse
| <<<10% OFF | YOUR            | FIRST | ORDER | WITH CODE: | FIRST10> |     |
| ---------- | --------------- | ----- | ----- | ---------- | -------- | --- |
| <FAST      | FREE SHIPPING>> |       |       |            |          |     |
<img_alt=Velvet>
| <<<<Fringe      | Benefits>     |         |              |             |          |            |
| --------------- | ------------- | ------- | ------------ | ----------- | -------- | ---------- |
| <<Posted        | by>           | <Velvet | Fashion>     | <on>        | <October | 1, 2018>>> |
| <<Fall          | is undeniably |         | the          | best season | for      | fashion    |
| for             | a multitude   |         | of reasons.> |             |          |            |
| <img_alt=Fringe |               |         | Benefits>>>  |             |          |            |
<<Search>
| <<Polarized |      | vs.      | UV Protection: | Velvet’s |     | Best Sunscreen> |
| ----------- | ---- | -------- | -------------- | -------- | --- | --------------- |
| <The        | Best | Sunblock | Sunscreen>>>>> |          |     |                 |
18

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Ground-truthParse
<<Menu>
<img_src=ftg_webheader>
| <<<Spin-Off | Games> |     |     |     |
| ----------- | ------ | --- | --- | --- |
<<Fairytale Games is a growing universe. Because of this, we have and
| will continue | to grow | spin-off | games | that utilize characters, |
| ------------- | ------- | -------- | ----- | ------------------------ |
storylines, and even poke fun of our games. Keep checking back and
| you just might | be surprised |     | at what you | see!> |
| -------------- | ------------ | --- | ----------- | ----- |
<<Rumplestiltskin!>
| <Super Fairytale | Fighters     |     | 2>> |     |
| ---------------- | ------------ | --- | --- | --- |
| <<<Share         | this:>       |     |     |     |
| <<Twitter>       | <Facebook>>> |     |     |     |
<Loading...>>>>
| <<Leave a Reply> |            |         |                    |     |
| ---------------- | ---------- | ------- | ------------------ | --- |
| <<<Your email    | address    | will    | not be published.> |     |
| <<Required       | fields are | marked> | <*>>>              |     |
| <<Comment>       | <*>>>>>>   |         |                    |     |
PredictedParse
<<Menu>
<img_src=cropped-blogheader>
| <<<Fairytale | Games> |     |     |     |
| ------------ | ------ | --- | --- | --- |
<<Fairytale Games is a growing universe. Because of this, we are
excited to continue to grow spin-off games that utilize characters,
storylines, and even poke fun of our games. Keep checking back and
| you just    | might be surprised |         | at what | you see!> |
| ----------- | ------------------ | ------- | ------- | --------- |
| <<Fairytale | Games>             |         |         |           |
| <Fairytale  | Games on           | Steam>> |         |           |
| <<<Share    | this:>             |         |         |           |
| <<Twitter>  | <Facebook>>>       |         |         |           |
<Loading...>>>>
| <<Leave a Reply> |            |        |                    |     |
| ---------------- | ---------- | ------ | ------------------ | --- |
| <<<Your email    | address    | will   | not be published.> |     |
| <<Required       | fields are | marked |                    |     |
19

Pix2Struct:ScreenshotParsingasPretrainingforVisualLanguageUnderstanding
Ground-truthParse
| <<<<Coronavirus |     | Update! |     | We are | open and | ready to | help you.> |
| --------------- | --- | ------- | --- | ------ | -------- | -------- | ---------- |
<We are conducting most of our appointments via phone to help prevent
| the spread      |     | of the         | virus.>> |          |          |           |         |
| --------------- | --- | -------------- | -------- | -------- | -------- | --------- | ------- |
| <Chapter        | 13  | Coronavirus    |          | Update>> |          |           |         |
| <<img_src=Logoo |     | img_alt=Stamps |          |          | & Stamps | Attorneys | At Law> |
<img_src=Phone>
| <Contact | for        | a free | Initial     |     | Consultation> |     |     |
| -------- | ---------- | ------ | ----------- | --- | ------------- | --- | --- |
| <<Call   | Us> <(937) |        | 247-6447>>  |     |               |     |     |
| <<Text   | Us> <(937) |        | 265-6418>>> |     |               |     |     |
<<Home> <About> <Articles> <Videos> <Testimonials> <Tax Relief> <News>
| <Podcasts> | <Rate |     | Us> <Contact>> |     |     |     |     |
| ---------- | ----- | --- | -------------- | --- | --- | --- | --- |
<<We can provide the guidance you need to get through stressful family>
| <disputes             | with | your         | rights             |     | and interests | intact.>> |     |
| --------------------- | ---- | ------------ | ------------------ | --- | ------------- | --------- | --- |
| <<<img_src=Bankruptcy |      |              | img_alt=Bankruptcy |     |               | Overview> |     |
| <<Bankruptcy>         |      | <Overview>>> |                    |     |               |           |     |
<img_src=Criminal-Defense1
| img_alt=Criminal |     |     | Defense | &   | Traffic | Offenses>>> |     |
| ---------------- | --- | --- | ------- | --- | ------- | ----------- | --- |
PredictedParse
| <<<<Coronavirus |     | Update! |     | We are | open and | ready to | help you.> |
| --------------- | --- | ------- | --- | ------ | -------- | -------- | ---------- |
<We are conducting most of our appointments via phone to help prevent
| the spread     |      | of infection.>> |        |     |          |           |         |
| -------------- | ---- | --------------- | ------ | --- | -------- | --------- | ------- |
| <CLICK         | HERE | FOR MORE        | INFO>> |     |          |           |         |
| <<img_src=logo |      | img_alt=Stamps  |        |     | & Stamps | Attorneys | At Law> |
<img_src=phone>
| <<<Call | Us>     | <(904)     | 222-2222>>   |     |     |     |     |
| ------- | ------- | ---------- | ------------ | --- | --- | --- | --- |
| <<Text  | Us>     | <(904)     | 222-2222>>>> |     |     |     |     |
| <<Home> | <About> | <Articles> |              | <   |     |     |     |
20