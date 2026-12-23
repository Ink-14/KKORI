from src.engines.configs.rule_builder import RuleBuilder, AND, OR, NOT, tag, tags, tag_form, form, forms, lemma, batchim, longer, SpacingRule, KoSpellRules
from src.models.interface import Tag, TagGroup, SpellErrorType
from src.engines.configs.rule_constants import 보조용언_FORMS, 피우다_TARGETS, 펴다_TARGETS, NUMBER_DETERMINERS, 켜다_TARGETS, 째_TARGETS

def rule() -> RuleBuilder:
    return RuleBuilder(SpellErrorType.COMPLEX)

_SPELLING_SPACING = [
    *rule().id("COMPLEX_@@년도")
    .tag(Tag.일반명사)
    .form("년도").if_not_spaced()
    .msg("'{dform[0]} 연도'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_안주 거리")
    .tag_form(Tag.일반명사, "안주")
    .tag_form(Tag.의존명사, "거리").if_spaced()
    .msg("'안줏거리'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_파투 나다")
    .tag_form(Tag.일반명사, "파토")
    .AND(tag(Tag.동사), forms({"나", "내"})).if_not_spaced()
    .msg("'파투 {form[1]}다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_흩트리+보조용언")
    .tag_form(Tag.동사, "흐트리")
    .tag(Tag.연결어미)
    .AND(tag(Tag.보조용언), forms(보조용언_FORMS)).if_not_spaced()
    .msg('\'흩트려 merge(({dform[2]}, "보조용언"), ("다", "종결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("COMPLEX_갖다 놓다+띄어쓰기")
    .tag_form(Tag.동사, "가")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "놓").if_not_spaced()
    .msg("'갖다 놓다'로 써야 합니다.").build(),

    *rule().id("COMPLEX_때_오타+띄어쓰기")
    .NOT(tag_form(Tag.동사, "쓰"))
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .form("떄")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"ᆯ\", \"관형사형전성어미\")) 때'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_쓸데_오타+띄어쓰기_1")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .forms({"때", "떄"})
    .tag_form(Tag.형용사, "없").if_spaced()
    .msg("'쓸데없다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_쓸데_오타+띄어쓰기_2")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .forms({"때", "떄"})
    .tag_form(Tag.일반부사, "없이").if_spaced()
    .msg("'쓸데없이'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_뜬금_오타+띄어쓰기_1")
    .tag_form(Tag.일반명사, "뜬끔")
    .tag_form(Tag.형용사, "없").if_spaced()
    .msg("'뜬금'이 올바른 표현입니다. 또한 '뜬금없다'로 붙여 써야 합니다.").build(),

    *rule().id("COMPLEX_뜬금_오타+띄어쓰기_2")
    .tag_form(Tag.일반명사, "뜬끔")
    .tag_form(Tag.일반부사, "없이").if_spaced()
    .msg("'뜬금'이 올바른 표현입니다. 또한 '뜬금없이'로 붙여 써야 합니다.").build(),

    *rule().id("COMPLEX_피우다_오타+띄어쓰기_1")
    .AND(tag(Tag.일반명사), forms(피우다_TARGETS))
    .any().opt()
    .tag_form(Tag.동사, "피").if_not_spaced()
    .msg("'{form[0]}batchim(\"을\", \"를\") 피우다'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_펴다_오타+띄어쓰기_1")
    .AND(tag(Tag.일반명사), forms(펴다_TARGETS)).context()
    .any().opt().context()
    .tag_form(Tag.동사, "피").if_not_spaced()
    .msg("'{form[0]}batchim(\"을\", \"를\") 펴다'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("COMPLEX_펴다_오타+오활용")
    .AND(tag(Tag.일반명사), forms(펴다_TARGETS)).context()
    .any().opt().context()
    .tag_form(Tag.동사, "피")
    .AND(tag(Tag.연결어미), forms({"ᆯ려고", "ᆯ라고"}))
    .msg("'{form[0]}batchim(\"을\", \"를\") merge((\"펴\", \"동사\"), (\"려고\", \"연결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_펴다_오타+띄어쓰기+오활용").rank(1)
    .AND(tag(Tag.일반명사), forms(펴다_TARGETS)).context()
    .any().opt().context()
    .tag_form(Tag.동사, "피").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"ᆯ려고", "ᆯ라고"}))
    .msg("'{form[0]}batchim(\"을\", \"를\") merge((\"펴\", \"동사\"), (\"려고\", \"연결어미\"))'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("COMPLEX_별의별_오타+띄어쓰기")
    .tag_form(Tag.일반명사, "별")
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.관형사, "별")
    .msg("'별의별'이 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_ㄴ다잖아_MIF+띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tags({Tag.의존명사, Tag.동사}), form("대")).if_spaced()
    .tag(Tag.긍정지정사).opt()
    .tag_form(Tag.종결어미, "잖아")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"ᆫ\", \"관형사형전성어미\"), (\"다\", \"연결어미\"))잖아'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_선어말어미+을 게")
    .tag(Tag.선어말어미).context()
    .tag_form(Tag.종결어미, "을께")
    .msg("'게'가 올바른 표현입니다. 또한 '게'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_새어나가다 REP+띄어쓰기")
    .tag_form(Tag.동사, "세어나가")
    .msg("'새어 나가다'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_쯤 REP+띄어쓰기")
    .tag_form(Tag.일반명사, "때")
    .tag_form(Tag.의존명사, "즈음").if_spaced()
    .msg("'쯤'이 올바른 표현입니다. 또한 '쯤'을 앞 말에 붙여 써야 합니다.").build(),
    
    *rule().id("COMPLEX_쯤 REP+띄어쓰기_2")
    .tags({Tag.일반명사, Tag.의존명사, Tag.숫자, Tag.일련번호})
    .tag_form(Tag.일반명사, "쯔음").if_spaced()
    .msg("'쯤'이 올바른 표현입니다. 또한 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("COMPLEX_쯤 REP+띄어쓰기_3")
    .tags({Tag.일반명사, Tag.의존명사, Tag.숫자, Tag.일련번호})
    .tag_form(Tag.일반명사, "쯔음").if_spaced()
    .msg("'쯤'이 올바른 표현입니다. 또한 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("COMPLEX_쯤 REP+띄어쓰기_예외").rank(1)
    .tag(Tag.주격조사).context()
    .tag(Tag.숫자).context()
    .tag_form(Tag.의존명사, "일").context()
    .tag_form(Tag.일반명사, "쯔음").if_spaced()
    .msg("'쯤'이 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_즈음 REP+띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.일반명사, "쯔음").if_not_spaced()
    .msg("'즈음'이 올바른 표현입니다. 또한 앞 맢과 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_쳐들어가다 REP+띄어쓰기")
    .tag_form(Tag.동사, "처들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "가").if_spaced()
    .msg("'쳐들어가다'로 써야 합니다.").build(),
    
    *rule().id("COMPLEX_~자 말자 MIF+띄어쓰기")
    .tag_form(Tag.일반부사, "다").context()
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "자")
    .tag_form(Tag.보조용언, "말").if_spaced()
    .tag_form(Tag.연결어미, "자")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"자마자\", \"연결어미\"))'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_발 붙히다 MIF+띄어쓰기")
    .tag_form(Tag.일반명사, "발")
    .tag_form(Tag.동사, "붙히").if_spaced()
    .msg("'발붙이다'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_오활용+오어미")
    .tag_form(Tag.동사, "치루")
    .AND(tag(Tag.연결어미), forms({"ᆯ려고", "ᆯ라고"}))
    .msg("'merge((\"치르\", \"동사\"), (\"려고\", \"연결어미\"))'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_새어 나오다_REP+띄어쓰기").rank(1)
    .tag_form(Tag.동사, "세")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "나오").if_not_spaced()
    .msg("'새어 나오다'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_체하다_REP+띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "채").if_not_spaced()
    .tag_form(Tag.동사, "하").if_not_spaced().context()
    .msg("'체하다'의 오타가 아닌가요? 또한 '체하다'든, '채'든 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("COMPLEX_채_REP+띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "체").if_not_spaced()
    .tag(Tag.동사).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "있").context()
    .tag_form(Tag.명사형전성어미, "음").context()
    .tag(Tag.목적격조사).context()
    .msg("'그대로'의 의미인 경우 '채'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("COMPLEX_채_REP+띄어쓰기_2")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .tag_form(Tag.관형사형전성어미, "은")
    .tag_form(Tag.의존명사, "체").if_not_spaced()
    .tag(Tag.일반명사).context()
    .tags({Tag.동사파생접미사, Tag.관형격조사, Tag.부사격조사}).context()
    .msg("'채'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),

    

    *rule().id("COMPLEX_헤쳐 나가다 REP+띄어쓰기")
    .tag_form(Tag.동사, "해치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나가").if_not_spaced()
    .msg("'헤쳐 나가다'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_돌려주다 REP+띄어쓰기")
    .tag_form(Tag.동사, "둘리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_spaced()
    .msg("'돌려주다'의 오타가 아닌가요? 오타라면 '돌려주다'로 붙여 써야 합니다.").build(),

    *rule().id("COMPLEX_묻히다_띄어쓰기")
    .any()
    .tag_form(Tag.동사, "뭍히").if_not_spaced()
    .msg("'묻히다'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("COMPLEX_얼토당토않다_REP+띄어쓰기")
    .tag_form(Tag.일반부사, "얼토당토")
    .tag_form(Tag.형용사, "없").if_spaced()
    .msg("'얼토당토않다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_얼토당토않다_MIF_띄어쓰기")
    .tag_form(Tag.일반부사, "얼토당토")
    .tag_form(Tag.동사, "않").if_spaced()
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'얼토당토않은'이 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_피우다or치다_REP+띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"난리"}))
    .any().opt()
    .tag_form(Tag.동사, "피").if_not_spaced()
    .msg('\'{form[0]}batchim("을", "를") 피우다\' 또는 \'치다\'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("COMPLEX_웬일_MIF+붙여쓰기")
    .tag_form(Tag.관형사, "왠")
    .tag_form(Tag.일반명사, "일").if_spaced()
    .msg("'웬일'이 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_덮혀+이중피동")
    .tag_form(Tag.동사, "덮히")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'merge((\"덮이\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_관형사+번재_SHIFT")
    .AND(tag(Tag.관형사), forms(NUMBER_DETERMINERS))
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .tag_form(Tag.체언접두사, "재").if_not_spaced()
    .msg("'{form[0]} 번째'의 오타가 아닌가요?").build(),
    
    *rule().id("COMPLEX_켜다_REP+띄어쓰기")
    .AND(tag(Tag.일반명사), forms(켜다_TARGETS))
    .tag_form(Tag.명사파생접미사, "들").opt().context()
    .tags({Tag.보조사}).opt().context()
    .tag_form(Tag.동사, "키").if_not_spaced()
    .any()
    .msg("'{form[0]}batchim(\"을\", \"를\") 켜다'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_뛰쳐나가다_REP+띄어쓰기")
    .tag_form(Tag.동사, "뛰")
    .tag_form(Tag.보조용언, "지")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나가").if_spaced()
    .msg("'뛰쳐나가다'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_급한 대로_REP+띄어쓰기")
    .tag_form(Tag.형용사, "급하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다. '급하지만'의 의미인 경우, '급한 대로'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_몰아붙이다_REP+띄어쓰기")
    .tag_form(Tag.동사, "몰")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "붙히").if_spaced()
    .msg("'몰아붙이다'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_쑤다").rank(2)
    .tag_form(Tag.일반명사, "죽").context()
    .tag_form(Tag.동사, "쓰").if_not_spaced()
    .msg("'죽 쑤다'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_새_REP+띄어쓰기").rank(2)
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.일반명사, "세").if_not_spaced()
    .tag_form(Tag.일반부사, "없이").context()
    .msg("'사이'의 의미라면 '새'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_제때_REP+띄어쓰기")
    .tag_form(Tag.체언접두사, "재")
    .tag_form(Tag.일반명사, "때").if_spaced()
    .msg("'제때'의 오타가 아닌가요?").build(),
    
    *rule().id("COMPLEX_휘둥그레지다_REP+띄어쓰기")
    .forms({"휘동그레", "휘동그래", "휘둥그래"})
    .tag_form(Tag.동사, "지")
    .msg("'휘둥그레지다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_세다_REP+띄어쓰기")
    .tag_form(Tag.일반명사, "힘")
    .tag_form(Tag.형용사, "쌔").if_spaced()
    .msg("'힘세다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_세다_REP+띄어쓰기_2")
    .tag_form(Tag.일반명사, "힘")
    .form("쌘").if_spaced()
    .msg("'힘센'이 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_움츠러들다_MIF+띄어쓰기")
    .tag_form(Tag.동사, "움츠리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "들").if_spaced()
    .msg("'움츠러들다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_때려 맞히다_REP+띄어쓰기")
    .tag_form(Tag.동사, "때리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "맞추").if_not_spaced()
    .msg("'때려 맞히다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_~째_REP+붙여쓰기")
    .tag_form(Tag.일반명사, "뿌리")
    .tag_form(Tag.명사파생접미사, "채").if_spaced()
    .msg("'뿌리째'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_ㄹ테면_REP+띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"}))
    .tag_form(Tag.동사, "태").if_not_spaced()
    .tag_form(Tag.연결어미, "면")
    .msg("'테면'이 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_줄_SHIFT+띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "쭐").if_not_spaced()
    .msg("'줄'의 오타가 아닌가요? 또한 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_밤을 새다_REP+띄어쓰기")
    .tag_form(Tag.일반명사, "밤")
    .tag_form(Tag.동사, "새").if_spaced()
    .NOT(tag_form(Tag.연결어미, "도록")).context()
    .msg("'밤새우다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_뭐 하냐고_REP+띄어쓰기")
    .tag_form(Tag.감탄사, "뭐")
    .tag_form(Tag.감탄사, "햐").if_not_spaced()
    .tag_form(Tag.동사, "나")
    .tag_form(Tag.연결어미, "고")
    .msg("'뭐 하냐고'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_째_REP+띄어쓰기")
    .forms(째_TARGETS)
    .tag_form(Tag.의존명사, "채").if_spaced()
    .msg("'{form[0]}째'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_흘러들어 가다_MIF+띄어쓰기")
    .tag_form(Tag.동사, "흘리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "들어가")
    .msg("'흘러'의 오타가 아닌가요? 또한 '흘러들어 가다'로 띄어 써야 합니다.").build(),
    
    *rule().id("COMPLEX_가려져 버리다_MIF+띄어쓰기")
    .tag_form(Tag.동사, "가리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "저버리").if_not_spaced()
    .msg("'가려져 버리다'의 오타가 아닌가요?").build(),

    *rule().id("COMPLEX_밀어붙이다_MIF+띄어쓰기")
    .tag_form(Tag.동사, "밀")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "붙히").if_spaced()
    .msg("'밀어붙이다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_욱여 박다_REP+띄어쓰기")
    .tag_form(Tag.동사, "우기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "박").if_not_spaced()
    .msg("'욱여 박다'가 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_윗 방향_ADD+띄어쓰기")
    .tag_form(Tag.관형사, "윗")
    .tag_form(Tag.일반명사, "방향").if_not_spaced()
    .msg("'위 방향'이 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_아랫 방향_ADD+띄어쓰기")
    .tag_form(Tag.관형사, "아랫")
    .tag_form(Tag.일반명사, "방향").if_not_spaced()
    .msg("'아래 방향'이 올바른 표현입니다.").build(),

    *rule().id("COMPLEX_아니꼬워하다_MIF_붙여쓰기")
    .tag_form(Tag.감탄사, "아니")
    .tag_form(Tag.동사, "꼬오").if_not_spaced()
    .tag_form(Tag.연결어미, "어").if_overlapped()
    .tag_form(Tag.보조용언, "하").if_spaced()
    .msg("'아니꼬워하다'가 올바른 표현입니다.").build(),
    
    *rule().id("COMPLEX_벌게지다_REP+띄어쓰기")
    .tags({Tag.일반명사, Tag.의존명사})
    .tag_form(Tag.동사, "벌개지").if_not_spaced()
    .msg("'벌개지다'가 올바른 표현입니다. 또한 앞 말과 띄어 써야 합니다.").build(),
]

COMPLEX_LOANWORD = [
    *rule().id("COMPLEX_LW_벤치마킹_REP+붙여쓰기")
    .form("밴치")
    .tag_form(Tag.일반명사, "마킹").if_spaced()
    .msg("'벤치마킹(bench-marking)'이 올바른 표기입니다.").build(),
]

COMPLEX_ERRORS: list[KoSpellRules] = [
    *_SPELLING_SPACING,
    *COMPLEX_LOANWORD,
]