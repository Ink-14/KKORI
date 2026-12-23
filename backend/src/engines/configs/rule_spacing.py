from src.engines.configs.rule_builder import RuleBuilder, AND, OR, NOT, tag, tags, tag_form, form, forms, lemma, batchim, longer, length, SpacingRule, KoSpellRules
from src.models.interface import Tag, TagGroup, SpellErrorType
from src.engines.configs.rule_constants import NUMBER_DETERMINERS, MONEY_DETERMINERS, 되다_MUST_ATTACHED, 되다_MUST_SPACED, 받다_MUST_ATTACHED, 있다_없다_띄어쓰기_set, 없다_MUST_ATTACHED, 없다_SHOULD_ATTACHED, 없다_띄어쓰기_set, 날짜_FORMS, 날짜_의존명사_FORMS, 단위_FORMS, 하다_MUST_ATTACHED, 하다_SHOULD_ATTACHED, 복합_3_동사들, 보조용언_FORMS, 하다_XSA_MUST_ATTACHED, 하다_XSA_MAG_MUST_ATTACHED, 하다_VV_MAG_MUST_ATTACHED, 분_MUST_ATTACHED_NOUNS, 분_MUST_SPACED_NOUNS, 분_MAY_ATTACHED_NOUNS, 상_MUST_ATTACHED, 하다_XSA_XR_MUST_ATTACHED, 시키다_NOUNS_MUST_ATTACHED, 단위일반명사_FORMS, 단위의존명사_FORMS, 데_CONTEXT_NOUNS, 데_CONTEXT_XR, 색상_ADJ_FORMS, 하다_MAY_ATTACHED, 하다_DENYS, 직_MUST_ATTACHED_NOUNS, 만하다_MUST_ATTACHED_NOUNS, 색상_NOUNS, 데_DENY_NOUNS, 따오다_TARGETS
from src.engines.configs.rule_helper import word_3, NNG_and_NNG, NNG_and_some, VV_EC_VV

def rule() -> RuleBuilder: # type: ignore
    return RuleBuilder(SpellErrorType.SPACING)

GENERAL_SPACING_ERRORS: list[KoSpellRules] = [
    *rule().id("GENERAL_연결어미 어_ 뒤 일반명사+동사파생접미사_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "어")
    .tag(Tag.일반명사).if_not_spaced()
    .tag_form(Tag.동사파생접미사, "하")
    .msg("'{dform[1]}하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_되다_관형사뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미).context()
    .AND(tag(Tag.일반명사), NOT(forms(되다_MUST_SPACED)))
    .tag_form(Tag.동사, "되").if_not_spaced()
    .NOT(tag_form(Tag.선어말어미, "시")).context()
    .msg("'{dform[0]}'batchim(\"을\", \"를\") 꾸미는 말이 있으므로 '{dform[0]} 되다'로 띄어 써야 합니다.").build(),

    *rule().id("GENERAL_대명사_주격조사_용언_띄어쓰기")
    .tag(Tag.대명사).context()
    .tag(Tag.주격조사)
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("GENERAL_되다_예외들_띄어쓰기")
    .AND(tag(Tag.일반명사), forms(되다_MUST_SPACED))
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'{dform[0]} 되다'로 띄어 써야 합니다.").build(),

    *rule().id("명사_되다_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "되").if_spaced()
    .msg("'{dform[0]}되다'로 붙여 써야 합니다.").build(),
    
    *rule().id("화_되다_붙여쓰기")
    .tag_form(Tag.명사파생접미사, "화")
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'되다'를 앞 말과 붙여 써야 합니다.").build(),

    # *rule()
    # .tags({Tag.일반명사, Tag.대명사, Tag.고유명사})
    # .tag(Tag.수사).if_not_spaced()
    # .msg("수사 앞은 띄어 써야 합니다.").build(),

    # *rule()
    # .tags({Tag.일반명사, Tag.대명사}).context()
    # .tag(Tag.관형사).if_not_spaced()
    # .msg("관형사 앞을 띄어 써야 합니다.").build(),

    *rule().id("쉼표_띄어쓰기")
    .NOT(tag(Tag.숫자)).context()
    .tag_form(Tag.구분부호, ",")
    .NOT(tags({Tag.숫자, Tag.닫는부호, Tag.구분부호, Tag.종결부호, Tag.여는부호, Tag.해시태그, Tag.알파벳})).if_not_spaced()
    .msg("쉼표 뒤에 띄어쓰기가 없습니다.").build(),

    *rule().id("보격조사 되다_띄어쓰기")
    .tag(Tag.보격조사)
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'되다'를 띄어 써야 합니다.").build(),
    
    *rule().id("어야겠다_붙여쓰기")
    .tag_form(Tag.연결어미, "어야")
    .tag_form(Tag.선어말어미, "겠").if_spaced()
    .msg("'~야겠다'로 붙여 써야 합니다.").build(),
    
    *rule().id("부사_보조용언_띄어쓰기")
    .tag(Tag.일반부사)
    .tag(Tag.보조용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, "보조용언"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("GENERAL_일반명사_보조사_일반명사_종결어미_띄어쓰기")
    .tag(Tag.일반명사)
    .tag(Tag.보조사)
    .tag(Tag.일반명사).if_not_spaced()
    .tag(Tag.긍정지정사).context()
    .tag(Tag.종결어미).context()
    .tag(Tag.종결부호).context()
    .msg("'{dform[2]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("GENERAL_부사격조사+보조사+용언_띄어쓰기")
    .tag(Tag.부사격조사).context()
    .tag(Tag.보조사)
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
]

_SPACING_ERRORS = [
    # *rule()
    # .tag(Tag.숫자)
    # .tag(Tag.수사)
    # .opt()
    # .forms(MONEY_DETERMINERS)
    # .if_not_spaced()
    # .msg("통화 단위를 띄어 써야 합니다.")
    # .build(),
]

_NNB = [
    *rule().id("NNB_체언 뒤_띄어쓰기")
    .tags({Tag.일반명사, Tag.의존명사, Tag.명사파생접미사, Tag.의존명사, Tag.명사형전성어미, Tag.대명사, Tag.알파벳})
    .tag(Tag.닫는부호).opt()
    .AND(tag(Tag.의존명사), forms({"쪽", "측", "때문", "및", "따위", "시", "무렵", "건", "등등", "내", "겸"})).if_not_spaced()
    .msg("'{dform[0]} {form[0]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"사실"}))
    .tag(Tag.의존명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_고유명사 뒤_띄어쓰기")
    .tags({Tag.고유명사})
    .tag(Tag.닫는부호).opt()
    .AND(tag(Tag.의존명사), forms({"때문", "입장"})).if_not_spaced()
    .msg("'{dform[0]} {form[0]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_의존명사 뒤_띄어쓰기")
    .tag(Tag.의존명사)
    .AND(tag(Tag.의존명사), forms({"중"})).if_not_spaced()
    .msg("'중'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_연결어미 뒤_띄어쓰기")
    .tag(Tag.연결어미)
    .AND(tag(Tag.의존명사), forms({"등등", "중"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_몇_띄어쓰기")
    .form("몇")
    .AND(tag(Tag.의존명사), forms({"번", "개", "명", "년", "대", "마리", "달", "분", "점", "초", "시간", "달", "개월", "세기", "발", "푼"})).if_not_spaced()
    .msg("'몇 {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사 뒤_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형사, Tag.관형격조사})
    .AND(tag(Tag.의존명사), forms({"채", "바", "적", "둥", "척", "리", "뻔", "터", "줄", "대로", "김", "등", "셈", "법", "장", "살", "이", "식"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\",\"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_관형사형전성어미 뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.의존명사), forms({"놈", "곳", "겸", "이", "모양", "턱"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_관형사형전성어미 ㄴ 뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "는", "은"}))
    .AND(tag(Tag.의존명사), forms({"격", "자", "편", "양", "식", "바람", "참", "쪽", "체"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_숫자 뒤_띄어쓰기")
    .tag(Tag.숫자)
    .AND(tag(Tag.의존명사), forms({"격"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_수사 뒤_띄어쓰기")
    .tag(Tag.수사)
    .AND(tag(Tag.의존명사), forms({"중", "가지"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사형전성어미 ㄹ 뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"}))
    .AND(tag(Tag.의존명사), forms({"시", "즈음", "법", "판"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_이그저_의존명사_붙여쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"}))
    .AND(tag(Tag.의존명사), forms({"따위", "놈", "분", "쪽", "자"})).if_spaced()
    .msg("'{form[0]}{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NNB_이그저_의존명사_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"}))
    .AND(tag(Tag.의존명사), forms({"녀석", "때문", "새끼"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_여러_의존명사_띄어쓰기")
    .tag_form(Tag.관형사, "여러")
    .AND(tag(Tag.의존명사), forms({"번", "개", "명", "발", "마리"})).if_not_spaced()
    .msg("'여러 {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_여러_일반명사_띄어쓰기")
    .tag_form(Tag.관형사, "여러")
    .tags({Tag.일반명사, Tag.고유명사}).if_not_spaced()
    .msg("'여러 {dform[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_MAG_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "은"}))
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .tag(Tag.보조사).opt().context()
    .AND(tag(Tag.일반부사), forms({"겨우", "고작", "꽤", "딱", "불과", "아직", "오래", "정확히", "기껏해야", "대략", "무려", "상당히", "어느덧", "어언", "얼마나", "이제", "좀", "채"})).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_MM_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "은"}))
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .any().opt().context()
    .AND(tag(Tag.관형사), forms({"몇", "약", "단", "한", "수"} | NUMBER_DETERMINERS)).context()
    .tags({Tag.숫자, Tag.의존명사}).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_MM_2_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "은"}))
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .any().opt().context()
    .AND(tag(Tag.관형사), forms({"몇", "약", "단", "한", "수"} | NUMBER_DETERMINERS)).context()
    .forms(날짜_의존명사_FORMS).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_NNG_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .tag(Tag.보조사).opt().context()
    .AND(tag(Tag.일반명사), forms({"며칠", "얼마"})).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_SN_띄어쓰기")
    .NOT(tag(Tag.긍정지정사)).context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .tag(Tag.보조사).opt().context()
    .tag(Tag.숫자).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_VA_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .tag(Tag.보조사).opt().context()
    .AND(tag(Tag.형용사), forms({"오래"})).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_JKS_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .tag(Tag.주격조사).context()
    .msg("시간의 흐름을 나타내는 경우, '지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_날짜_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .forms(날짜_FORMS).context()
    .AND(tag(Tag.의존명사), forms({"만"})).context()
    .msg("'지'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_지_날짜_2_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .forms(날짜_FORMS).context()
    .AND(tag(Tag.일반명사), forms({"동안", "간", "뒤"})).context()
    .msg("'지'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_지_날짜_3_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .forms(날짜_FORMS).context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.동사, "넘").context()
    .msg("'지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_지_날짜_4_몇 O_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .tag_form(Tag.수사, "몇").context()
    .forms(날짜_FORMS).context()
    .msg("'지'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_지_날짜_5_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "지").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .forms(날짜_FORMS).context()
    .AND(tag(Tag.명사파생접미사), forms({"째"})).context()
    .msg("'지'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사 한 뒤_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .AND(tag(Tag.의존명사), forms({"방", "푼", "닢", "아름", "명", "대", "벌", "마리", "바퀴", "시즌", "모금"})).if_not_spaced()
    .msg("'한 {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .tag_form(Tag.일반명사, "정도").context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_2_띄어쓰기")
    .NOT(form("다시")).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .AND(tags(TagGroup.조사), NOT(form("은"))).context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_3_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .AND(tag(Tag.보조사), forms({"도", "밖에"})).context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_4_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .AND(tags({Tag.명사파생접미사, Tag.의존명사}), forms({"쯤", "씩"})).context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_한 번_5_띄어쓰기")
    .tag_form(Tag.일반부사, "한번")
    .AND(tag(Tag.명사파생접미사), forms({"쯤", "씩"})).context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_6_빼고_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .tag_form(Tag.동사, "빼").context()
    .tag_form(Tag.연결어미, "고").context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_이라도_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "라도").context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_한 번_OO 한 번 없이_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_not_spaced()
    .tag_form(Tag.일반부사, "없이").context()
    .msg("'한 번'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_명사_외_띄어쓰기")
    .tags({Tag.일반명사, Tag.대명사, Tag.고유명사})
    .tag_form(Tag.의존명사, "외").if_not_spaced()
    .msg("'{dform[0]} 외'로 띄어 써야 합니다.").build(),

    *rule().id("NNB_명사_중_띄어쓰기")
    .tags({Tag.일반명사, Tag.대명사, Tag.고유명사})
    .tag_form(Tag.의존명사, "중").if_not_spaced()
    .msg("'{dform[0]} 중'으로 띄어 써야 합니다.")
    .detail("'중(中)'은 의존명사이므로 일부 합성어를 제외하고는 앞 말과 띄어 써야 합니다.\n\n합성어로 등재된 단어: 그중, 밤중, 한밤중, 은연중, 부재중, 오밤중, 무언중").build(),

    *rule().id("NNB_명사파생접미사_중_띄어쓰기")
    .tags({Tag.일반명사, Tag.대명사, Tag.알파벳})
    .tag(Tag.명사파생접미사)
    .tag_form(Tag.의존명사, "중").if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 중'으로 띄어 써야 합니다.").detail("'중(中)'은 의존명사이므로 일부 합성어를 제외하고는 앞 말과 띄어 써야 합니다.\n\n합성어로 등재된 단어: 그중, 밤중, 한밤중, 은연중, 부재중, 오밤중, 무언중").build(),

    *rule().id("NNB_관형사형전성어미_중_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "중").if_not_spaced()
    .msg("'중'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_일반명사_중_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"은연", "부재", "오밤", "무언"}))
    .tag_form(Tag.의존명사, "중").if_spaced()
    .msg("'{form[0]}중'으로 붙여 써야 합니다.").build(),

    *rule().id("NNB_은연중_붙여쓰기")
    .tag_form(Tag.어근, "은연")
    .tag_form(Tag.의존명사, "중").if_spaced()
    .msg("'은연중'으로 붙여 써야 합니다.").build(),

    *rule().id("NNB_숫자_뒤_단위_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.수사}), forms(NUMBER_DETERMINERS))
    .AND(tag(Tag.의존명사), NOT(forms({"월", "대", "도"}))).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_숫자_뒤_단위_2_띄어쓰기")
    .tag(Tag.숫자).context()
    .AND(tag(Tag.수사), forms(NUMBER_DETERMINERS))
    .AND(tag(Tag.의존명사), NOT(forms({"대", "도"}))).if_not_spaced() # '만 원대 상품' 같은 경우는 접사라 일단 오탐 억제용으로 등록, '도'의 경우 보조사 '도'를 오분석
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사_가지_띄어쓰기")
    .tag(Tag.관형사)
    .tag_form(Tag.의존명사, "가지").if_not_spaced()
    .msg("'{dform[0]} 가지'로 띄어 써야 합니다.").build(),
        
    *rule().id("NNB_숫자_여_단위명사_띄어쓰기")
    .tag(Tag.숫자)
    .tag_form(Tag.명사파생접미사, "여")
    .AND(tag(Tag.의존명사), forms(단위의존명사_FORMS)).if_not_spaced()
    .msg("'{dform[0]}{form[0]} {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_날짜_초/말_띄어쓰기")
    .tag(Tag.숫자)
    .forms({"월", "세기", "년"})
    .AND(tag(Tag.의존명사), forms({"초", "말"})).if_not_spaced()
    .msg("'{dform[0]}{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_간_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사})
    .tag_form(Tag.의존명사, "간").if_not_spaced()
    .NOT(tag(Tag.부사격조사)).context()
    .msg("'{dform[0]} 사이'의 의미인 경우, '{dform[0]} 간'으로 띄어 써야 합니다.").build(),

        *rule().id("NNB_간_띄어쓰기_SUPPRESS").sup(2)
        .forms({"며칠", "일주일"})
        .tag_form(Tag.의존명사, "간").if_not_spaced()
        .build(),
        
        *rule().id("NNB_간_띄어쓰기_SUP_2").sup(2)
        .tag(Tag.수사).context()
        .forms(날짜_FORMS).context()
        .tag_form(Tag.의존명사, "간").if_not_spaced().build(),

    *rule().id("NNB_간_2_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사})
    .tag(Tag.명사파생접미사)
    .tag_form(Tag.의존명사, "간").if_not_spaced()
    .NOT(tag(Tag.부사격조사)).context()
    .msg("'{dform[0]}{dform[1]} 사이'의 의미인 경우, '{dform[0]}{dform[1]} 간'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_간_3_띄어쓰기")
    .NOT(forms(날짜_FORMS))
    .tag_form(Tag.의존명사, "간").if_not_spaced()
    .tag(Tag.부사격조사).context()
    .msg("'간'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_간_4_띄어쓰기")
    .tag(Tag.일반부사) # 아무튼, 하여튼
    .tag_form(Tag.의존명사, "간").if_not_spaced()
    .msg("'{dform[0]} 간'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .AND(tag(Tag.의존명사), forms({"것"})).if_not_spaced()
    .NOT(tag_form(Tag.주격조사, "이")).opt().context()
    .tags(TagGroup.용언 | {Tag.긍정지정사, Tag.부정지정사, Tag.종결부호, Tag.종결어미, Tag.일반부사}).context()
    .NOT(tag_form(Tag.연결어미, "라거나")).context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
        *rule().id("NNB_것_띄어쓰기_SUP").sup(2)
        .tags({Tag.관형사형전성어미, Tag.관형격조사})
        .tag_form(Tag.의존명사, "것")
        .tag_form(Tag.긍정지정사, "이").context()
        .tag_form(Tag.연결어미, "라는").context().build(),

        *rule().id("NNB_것_띄어쓰기_SUP").sup(2)
        .tags({Tag.관형사형전성어미, Tag.관형격조사})
        .tag_form(Tag.의존명사, "것")
        .tag_form(Tag.긍정지정사, "이").context()
        .tag_form(Tag.연결어미, "요").context()
        .tag_form(Tag.구분부호, ",").build(),

    *rule().id("NNB_것_2_띄어쓰기")
    .AND(tags({Tag.관형사}), forms({"그딴", "그런", "다른", "모든", "이런", "그런", "이까짓"}))
    .AND(tag(Tag.의존명사), forms({"것", "거"})).if_not_spaced()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_3_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .AND(tag(Tag.의존명사), forms({"것"})).if_not_spaced()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.종결어미, "다").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_3_특수처리_띄어쓰기") #TODO - 토크나이저 비정상 동작
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .tag_form(Tag.글머리, "다.").if_not_spaced().context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_것_4_띄어쓰기")
    .NOT(forms({"이", "그", "저", "(", "'"}))
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tags({Tag.부사격조사, Tag.목적격조사, Tag.보조사, Tag.접속조사, Tag.부정지정사}).context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_것_5_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.형용사, "같").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_것_5_2_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.동사, "보").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_것_5_3_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.형용사파생접미사규칙활용, "답").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_것_6_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag(Tag.긍정지정사).context()
    .AND(tags({Tag.연결어미, Tag.종결어미}), NOT(forms({"라거나", "요", "라는"}))).context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_7_관형사형전성어미+것+tag_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tags({Tag.일반명사, Tag.의존명사, Tag.구분부호, Tag.기타특수문자, Tag.종결부호, Tag.닫는부호}).context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_8_~야 할 것_띄어쓰기")
    .tag_form(Tag.연결어미, "어야").context()
    .tag(Tag.보조용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_9_들_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.명사파생접미사, "들").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_10_또한_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.일반부사, "또한").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_11_말고_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.동사, "말").context()
    .tag_form(Tag.연결어미, "고").context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_것_12_적 건데_띄어쓰기").rank(2)
    .tag_form(Tag.일반부사, "언제").context()
    .tag_form(Tag.동사, "적")
    .tag_form(Tag.연결어미, "건데").if_not_spaced()
    .msg("'거'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_일반부사_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .AND(tag(Tag.일반부사), forms({"주로"})).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_동사집합_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.동사), forms({"좋아하", "도와주", "통하", "알", "보", "가지", "싫어하", "즐기", "모르", "변하", "바라보"})).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_바라보다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag(Tag.일반부사).opt().context()
    .tag_form(Tag.동사, "바라").context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "보").if_not_spaced().context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_통해") # ㄴ걸로 분해돼서 따로 작성
    .tag_form(Tag.종결어미, "ᆫ걸")
    .tag_form(Tag.동사, "통하").context()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("어")).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_~하게 여기다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.동사, "여기").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_띄어쓰기")
    .NOT(tag_form(Tag.형용사, "달")).context()
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .AND(tag(Tag.의존명사), forms({"거", "꺼"})).if_not_spaced()
    .NOT(tag_form(Tag.목적격조사, "ᆯ")).context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_걸_띄어쓰기_sup").sup(2)
        .tag_form(Tag.동사, "하").context()
        .tag_form(Tag.관형사형전성어미, "ᆯ")
        .tag_form(Tag.의존명사, "거").if_not_spaced()
        .AND(tag(Tag.긍정지정사), length(0)).context()
        .tag_form(Tag.종결어미, "지").context().build(),
    
    *rule().id("NNB_걸_1_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"그런", "딴", "모든", "어떤", "이런", "한", "그깟"}))
    .AND(tag(Tag.의존명사), forms({"거"})).if_not_spaced()
    .NOT(tag_form(Tag.목적격조사, "ᆯ")).context()
    .msg("'것'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_걸_2_띄어쓰기")
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tag(Tag.의존명사), forms({"거", "꺼"})).if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .AND(tag(Tag.동사), forms({"알"})).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_3_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"다는", "단", "란", "라는"}))
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_4_띄어쓰기")
    .tag_form(Tag.연결어미, "려고").context()
    .tag_form(Tag.보조용언, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_5_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag(Tag.일반명사).context()
    .tag(Tag.동사파생접미사).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_6_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"}))
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.동사, "그러").context()
    .tag_form(Tag.선어말어미, "었").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.")
    .detail("'~걸 그랬다'의 구성인 경우, '것'은 의존명사입니다. 따라서 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_걸_6_2_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆯ걸")
    .tag_form(Tag.동사, "그러").context()
    .tag_form(Tag.선어말어미, "었").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.")
    .detail("'~걸 그랬다'의 구성인 경우, '것'은 의존명사입니다. 따라서 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_7_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.동사, "보").context()
    .AND(tag(Tag.연결어미), forms({"니", "면"})).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.")
    .detail("'~는 것을 보니'의 구성인 경우, '것'은 의존명사입니다. 따라서 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_걸_8_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "거나").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_9_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "수").context()
    .tag_form(Tag.형용사, "있").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_두고 볼 수 없다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.동사, "두").context()
    .tag_form(Tag.연결어미, "고").context()
    .tag_form(Tag.동사, "보").context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "수").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_수_띄어쓰기")
    .tag_form(Tag.종결어미, "ᆫ걸")
    .tag_form(Tag.의존명사, "수").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_걸_토대로_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.일반명사, "토대").context()
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_용언+며_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "며").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_명사+종결부호_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag(Tag.일반명사).context()
    .tag(Tag.종결부호).context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_~ㄹ 뻔한 걸_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "뻔").context()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .tag_form(Tag.종결어미, "ᆫ걸")
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_~ㄹ 뻔한 걸_2_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "뻔").context()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_축하드리_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.일반명사, "축하").context()
    .tag_form(Tag.동사, "드리").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_2_축하드리_띄어쓰기")
    .tag_form(Tag.종결어미, "ᆫ걸")
    .tag_form(Tag.일반명사, "축하").context()
    .tag_form(Tag.동사, "드리").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_걸_~걸 ~기 위해_띄어쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).context()
    .tag_form(Tag.명사형전성어미, "기").context()
    .tag_form(Tag.동사, "위하").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),  

    *rule().id("NNB_걸_원하는 걸 ~기 위해_띄어쓰기")
    .tag_form(Tag.일반명사, "원").context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).context()
    .tag_form(Tag.명사형전성어미, "기").context()
    .tag_form(Tag.동사, "위하").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),    

    *rule().id("NNB_걸_ㄴ 걸 O는다_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).context()
    .tag_form(Tag.종결어미, "는다").context()
    .msg("'걸'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .any().opt().context()
    .any().opt().context()
    .AND(tag(Tag.형용사), forms({"있", "어딨", "좋", "낫", "없", "뻔하", "없"})).context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_2_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .tag(Tag.일반명사).context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_3_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"라는", "ᆫ", "는", "ᆫ다는", "다는"}))
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_3_1_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"라는", "는", "ᆫ다는", "다는"}))
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_3_2_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"라는", "는", "ᆫ다는", "다는"}))
    .tag_form(Tag.연결어미, "게").if_not_spaced()
    .msg("'게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_3_3_~단_띄어쓰기")
    .tag_form(Tag.선어말어미,"었").context()
    .tag_form(Tag.관형사형전성어미, "단")
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_게_4_띄어쓰기")
    .tags({Tag.보조사, Tag.일반명사}).context()
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_4_1_띄어쓰기") # TODO - 토크나이저 0.24.0 이후에 생긴 이슈
    .tag_form(Tag.명사형전성어미, "기").context()
    .tag_form(Tag.덧붙은받침, "ᆫ").context()
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).context()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_~던 게")
    .tag_form(Tag.관형사형전성어미, "던")
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이")
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_~ㄴ 게 있다면_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.동사, "있").context()
    .AND(tag(Tag.연결어미), forms({"다면", "으면"})).context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),    

    *rule().id("NNB_게_~었을 게_띄어쓰기")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이")
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_별의별 게_띄어쓰기")
    .tag_form(Tag.관형사, "별의별")
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .msg("'것/거'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_이란 게_띄어쓰기")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.관형사형전성어미, "란")
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .msg("'것/거'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_~게 있겠어_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.동사, "있").context()
    .tag_form(Tag.선어말어미, "겠").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_알 게 뭐냐_띄어쓰기")
    .tag_form(Tag.동사, "알")
    .tag_form(Tag.연결어미, "게").if_not_spaced()
    .tag_form(Tag.대명사, "뭐").context()
    .msg("'게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_딱 하나_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.일반부사, "딱").context()
    .tag_form(Tag.수사, "하나").context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_게_뻔하다_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .tag_form(Tag.의존명사, "것").if_not_spaced()
    .tag_form(Tag.주격조사, "이").context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.의존명사, "뻔").context()
    .tag_form(Tag.형용사파생접미사, "하").if_not_spaced().context()
    .msg("'것/게'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_만큼_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형격조사})
    .AND(tags({Tag.의존명사, Tag.부사격조사}), forms({"만큼"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\",\"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사_OO_하다_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형사}).context()
    .AND(tag(Tag.일반명사), forms({"생각"}))
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 꾸미는 말이 있으므로 '{form[0]} 하다'로 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사형전성어미_분_띄어쓰기")
    .tags({Tag.관형사형전성어미})
    .AND(tag(Tag.의존명사), forms({"분"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\",\"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_수_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "수").if_not_spaced()
    .msg("'수'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_수_2_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "수").if_not_spaced()
    .tag_form(Tag.보조사, "도").context()
    .msg("'수'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_듯_띄어쓰기")
    .tags({Tag.관형사형전성어미, Tag.관형사, Tag.관형격조사})
    .tag_form(Tag.의존명사, "듯").if_not_spaced()
    .msg("'듯'을 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_듯_띄어쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.형용사규칙활용, "그렇").context() # 그럴듯하다를 한 단어로 못 잡아서 추가
        .tags({Tag.관형사형전성어미, Tag.관형사, Tag.관형격조사})
        .tag_form(Tag.의존명사, "듯").if_not_spaced().build(),

    *rule().id("NNB_만하다_붙여쓰기").rank(4)
    .tag_form(Tag.의존명사, "만")
    .AND(tags({Tag.동사, Tag.형용사파생접미사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'만하다'로 붙여 써야 합니다.").build(),

    *rule().id("NNB_만하다_2_붙여쓰기").rank(2)
    .tags(TagGroup.용언)
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .AND(tags({Tag.동사, Tag.형용사파생접미사}), form("하")).if_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]})) 만하다'로 써야 합니다.").build(),

    *rule().id("NNB_숫자_만_띄어쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.의존명사)
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .NOT(tag_form(Tag.부사격조사, "으로")).context()
    .msg("'만'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_관형사_만_띄어쓰기")
    .forms(NUMBER_DETERMINERS | {"한"}).context()
    .AND(tag(Tag.의존명사), NOT(forms(날짜_FORMS | 단위_FORMS)))
    .tag_form(Tag.명사파생접미사, "여").opt()
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .msg("'만'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_만_띄어쓰기")
    .forms(날짜_FORMS | 단위_FORMS)
    .OR(tag_form(Tag.명사파생접미사, "여"), tag_form(Tag.의존명사, "차")).opt()
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .msg("'만'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_만_2_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .tag_form(Tag.보조사, "도").context()
    .msg("'만'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_격_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.의존명사, "격").if_not_spaced()
    .msg("'{dform[0]} 격'으로 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_NNG_ETM_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .AND(tag(Tag.일반명사), NOT(forms(데_DENY_NOUNS))).context()
    .AND(tag(Tag.동사파생접미사), NOT(form("시키"))).context()
    .any().context()
    .any().context()
    .NOT(tag(Tag.목적격조사)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_데_NNG_ETM_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.동사, "잘하").context()
        .tag_form(Tag.연결어미, "고").context()
        .tag_form(Tag.보조용언, "있").context()
        .tag_form(Tag.관형사형전성어미, "는")
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .AND(tag(Tag.일반명사), NOT(forms(데_DENY_NOUNS))).context().build(),

        *rule().id("NNB_데_NNG_ETM_띄어쓰기_SUP_2").sup(2)
        .tag_form(Tag.보조사, "밖에").context()
        .tag_form(Tag.일반부사, "안").context()
        .tag(Tag.동사).context()
        .tag_form(Tag.선어말어미, "었").context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced().build(),

        *rule().id("NNB_데_NNG_ETM_띄어쓰기_SUP_3").sup(2)
        .tag_form(Tag.일반부사, "못").context()
        .tag_form(Tag.동사, "미치").context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag_form(Tag.일반명사, "비유").context()
        .tag_form(Tag.동사파생접미사, "하").context()
        .tag_form(Tag.연결어미, "자면").context().build(),
        
        *rule().id("NNB_데_NNG_ETM_띄어쓰기_SUP_4").sup(2)
        .tag_form(Tag.연결어미, "게").context()
        .tag_form(Tag.동사, "하").context()
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.보조용언, "주").context()
        .tag_form(Tag.연결어미, "고").context()
        .tag_form(Tag.보조용언, "싶").context()
        .tag_form(Tag.선어말어미, "었").context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag_form(Tag.일반명사, "실패").context().build(),

        *rule().id("NNB_데_NNG_ETM_띄어쓰기_SUP_5").sup(2)
        .tag_form(Tag.의존명사, "수").context()
        .tag_form(Tag.보조사, "도").context()
        .tag_form(Tag.형용사, "있").context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag(Tag.일반명사).context()
        .tag_form(Tag.동사파생접미사, "하").context()
        .tag_form(Tag.연결어미, "거나").context().build(),

    *rule().id("NNB_데_JX_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .AND(tag(Tag.보조사), forms({"까지", "는", "다가", "만", "ᆫ"})).context() # '도'가 오탐이 많아서 일단 제외
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JXᆫ데다_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆫ데다")
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_는데다_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.보조사, "다").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JXㄴ데다가_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆫ데다가")
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JXㄴ데다가_2_띄어쓰기")
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "ᆫ데")
    .tag_form(Tag.보조사, "다가").if_not_spaced().context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JXㄴ데다_띄어쓰기")
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "ᆫ데")
    .tag_form(Tag.일반부사, "다").if_not_spaced().context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JX_MAG_다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .AND(tags({Tag.일반부사, Tag.보조사}), form("다")).if_not_spaced().context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JX_MAG_는데다_띄어쓰기")
    .tag_form(Tag.연결어미, "는데").if_not_spaced()
    .AND(tags({Tag.일반부사, Tag.보조사}), form("다")).if_not_spaced().context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JKB_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .AND(tag(Tag.부사격조사), forms({"서", "에"})).if_not_spaced().context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_JKS_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag(Tag.주격조사).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_동사_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .AND(tag(Tag.일반부사), NOT(form("마냥"))).opt().context()
    .AND(tag(Tag.동사), forms({"비하", "반하", "더하", "써먹", "거슬리", "쓰", "망설이", "앞장서", "그치", "들"})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_데_동사_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.명사형전성어미, "기").context()
        .tag_form(Tag.형용사규칙활용, "쉽").context()
        .tag_form(Tag.관형사형전성어미, "은").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag_form(Tag.동사, "쓰").context()
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.보조용언, "보").context()
        .tag_form(Tag.연결어미, "면").context().build(),
    
    *rule().id("NNB_데_동사_2_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆫ데")
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.동사), forms({"비하", "반하", "더하", "써먹", "거슬리", "쓰", "망설이", "앞장서"})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_데_동사_2_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.동사, "하").context()
        .tag_form(Tag.관형사형전성어미, "ᆫ")
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag(Tag.일반부사).opt().context()
        .tag_form(Tag.동사, "더하").context()
        .tag_form(Tag.연결어미, "며").build(),

        *rule().id("NNB_데_동사_2_띄어쓰기_SUP_2").sup(2)
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "것").context()
        .tag_form(Tag.보조사, "도").context()
        .tag_form(Tag.부정지정사, "아니").context()
        .tag_form(Tag.연결어미, "ᆫ데").build(),

    *rule().id("NNB_데_는 데 더해_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.일반부사, "더").context()
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced().context()
    .tag_form(Tag.연결어미, "어").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_동사규칙활용_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.동사규칙활용), forms({"잇"})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_보조용언_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.보조용언), forms({"들"})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_형용사_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.형용사), forms({"좋", "능하", "힘들"})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_형용사_2_띄어쓰기")
    .tag_form(Tag.연결어미, "는데")
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.형용사), forms({"좋", "능하", "힘들"})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_데_형용사_2_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.연결어미, "는데")
        .tag_form(Tag.일반부사, "어찌").context()
        .AND(tag(Tag.형용사), forms({"좋", "능하", "힘들"})).context().build(),

    *rule().id("NNB_데_명사_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tags({Tag.일반부사, Tag.관형사}).opt().context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .NOT(tags({Tag.관형격조사, Tag.보조사, Tag.일반명사, Tag.고유명사})).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_데_명사_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.일반부사, "굉장히").context()
        .tag_form(Tag.동사, "썩").context().opt()
        .tag_form(Tag.연결어미, "어").context().opt()
        .tag_form(Tag.동사, "넘치").context()
        .tag_form(Tag.연결어미, "어").context().opt()
        .tag_form(Tag.보조용언, "나").context().opt()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced().build(),

    *rule().id("NNB_데_명사_2_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag(Tag.일반명사).context()
    .tag(Tag.주격조사).context()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_명사_2_1_띄어쓰기")
    .tag_form(Tag.연결어미, "는데")
    .tag(Tag.일반명사).context()
    .tag(Tag.주격조사).context()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_명사_3_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag(Tag.보조사).opt().context()
    .tag(Tag.일반부사).opt().context()
    .tag(Tag.형용사).context()
    .tags({Tag.관형사형전성어미, Tag.연결어미}).context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_명사_4_띄어쓰기")
    .tag_form(Tag.연결어미, "는데")
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.형용사), NOT(form("같"))).context()
    .tags({Tag.관형사형전성어미, Tag.연결어미}).context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_명사_5_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag(Tag.일반부사).opt().context()
    .tag(Tag.어근).context()
    .tag(Tag.형용사파생접미사).context()
    .any().opt().context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_명사_6_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag(Tag.일반부사).opt().context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.명사파생접미사, "적").context()
    .tag(Tag.긍정지정사).context()
    .tag(Tag.관형사형전성어미).context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_명사_6_1_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag(Tag.일반부사).opt().context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.명사파생접미사, "적").context()
    .tag(Tag.부사격조사).context()
    .AND(tag(Tag.일반명사), forms(데_CONTEXT_NOUNS)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_어근_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.어근), forms(데_CONTEXT_XR)).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_애를 먹다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.일반명사, "애").context()
    .tag_form(Tag.목적격조사, "를").context()
    .any().opt().context()
    .tag_form(Tag.동사, "먹").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_애를 먹다_2_띄어쓰기")
    .tag_form(Tag.연결어미, "는데")
    .tag_form(Tag.일반명사, "애").context()
    .tag_form(Tag.목적격조사, "를").context()
    .any().opt().context()
    .tag_form(Tag.동사, "먹").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_영향을 끼치다_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "영향").context()
    .tag_form(Tag.목적격조사, "을").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_도움을 주다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "도움").context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "주").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_도움이 되다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "도움").context()
    .tag(Tag.보격조사).context()
    .tag_form(Tag.동사, "되").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
        *rule().id("NNB_데_도움이 되다_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.의존명사, "수").context()
        .tag_form(Tag.보조사, "밖에").context()
        .tag_form(Tag.형용사, "없").context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "데").if_not_spaced().build(),

    *rule().id("NNB_데_도움이 필요하다_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "도움").context()
    .tag_form(Tag.주격조사, "이").context()
    .tag(Tag.일반부사).context()
    .tag_form(Tag.일반명사, "필요").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_엎친 데 덮친 격_띄어쓰기")
    .tag_form(Tag.동사, "엎치").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.동사, "덮치").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "격").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_대해_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag_form(Tag.동사, "대하").context()
    .tag_form(Tag.연결어미, "어").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_오래 걸리다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반부사, "오래").context()
    .tag_form(Tag.동사, "걸리").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_시간이 걸리다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .tags({Tag.숫자, Tag.관형사, Tag.수사}).context()
    .forms(날짜_의존명사_FORMS).context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "걸리").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_시간을 쏟다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "시간").context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사불규칙활용, "쏟").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_시간을_소모하다_띄어쓰기")
    .tag_form(Tag.연결어미, "는데")
    .tag(Tag.일반명사).opt().context()
    .tag_form(Tag.일반명사, "시간").context()
    .any().opt().context()
    .any().opt().context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반명사, "소모").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_데_몇 O이 걸리다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.관형사, "몇").context()
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "걸리").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_몇 O이 걸리다_2_띄어쓰기")
    .tag_form(Tag.연결어미, "는데")
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.관형사, "몇").context()
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "걸리").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_시간_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag(Tag.숫자).context()
    .tag(Tag.붙임표).opt().context()
    .tag(Tag.숫자).opt().context()
    .forms(날짜_의존명사_FORMS).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNB_데_시간_띄어쓰기_sup").sup(2)
        .tag(Tag.관형사형전성어미)
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag(Tag.숫자).context()
        .tag(Tag.붙임표).opt().context()
        .tag(Tag.숫자).opt().context()
        .forms(날짜_의존명사_FORMS).context()
        .tags(TagGroup.조사).opt().context()
        .tag_form(Tag.동사, "기다리").context().build(),
        
        *rule().id("NNB_데_시간_띄어쓰기_sup_2").sup(2)
        .tag(Tag.관형사형전성어미)
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag(Tag.숫자).context()
        .tag(Tag.붙임표).opt().context()
        .tag(Tag.숫자).opt().context()
        .forms(날짜_의존명사_FORMS).context()
        .tag_form(Tag.부사격조사, "에").context().build(),
        
        *rule().id("NNB_데_시간_띄어쓰기_sup_3").sup(2)
        .tag(Tag.관형사형전성어미)
        .tag_form(Tag.의존명사, "데").if_not_spaced()
        .tag(Tag.숫자).context()
        .tag(Tag.붙임표).opt().context()
        .tag(Tag.숫자).opt().context()
        .forms(날짜_의존명사_FORMS).context()
        .tag_form(Tag.일반명사, "동안").context().build(),

    *rule().id("NNB_데_노력을 기울이다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "노력").context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "기울이").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_관형사형전성어미 ㄹ_뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"}))
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_모난 데 없다_띄어쓰기")
    .tag_form(Tag.형용사, "모나").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.형용사, "없").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_최적화되어 있다_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag_form(Tag.일반명사, "최적").context()
    .tag_form(Tag.명사파생접미사, "화").context()
    .tag_form(Tag.동사파생접미사, "되").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_있어서_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.동사, "있").context()
    .tag_form(Tag.연결어미, "어서").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_큰 역할을 하다_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.형용사, "크").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.일반명사, "역할").context()
    .tag_form(Tag.목적격조사, "을").context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_데_더 많은_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag_form(Tag.일반부사, "더").context()
    .tag(Tag.형용사).context()
    .tag(Tag.관형사형전성어미).context()
    .msg("'데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_이_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.의존명사, "이").if_not_spaced()
    .msg("'이'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_듯이_띄어쓰기")
    .any()
    .tag_form(Tag.의존명사, "듯이").if_not_spaced()
    .msg("'듯이'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_뿐_띄어쓰기")
    .tags({Tag.관형사형전성어미})
    .form("뿐").if_not_spaced()
    .NOT(form("더러")).context()
    .msg("동사/형용사 뒤의 '뿐'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_수O_띄어쓰기")
    .AND(tag(Tag.수사), forms({"수십", "수백", "수천", "수만", "수억", "수조", "수십만", "수백만", "수천만"}))
    .AND(tag(Tag.의존명사), forms({"개", "명"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_수_날짜 단위_띄어쓰기")
    .AND(tag(Tag.수사), forms({"수십", "수백", "수천", "수만", "수억", "수조"}))
    .AND(tag(Tag.의존명사), forms({"년", "개월"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_수_날짜 단위_간_붙여쓰기")
    .AND(tag(Tag.수사), forms({"수십", "수백", "수천", "수만", "수억", "수조"})).context()
    .AND(tag(Tag.의존명사), forms({"년", "개월"}))
    .tag_form(Tag.일반명사, "간").if_spaced()
    .msg("'{form[1]}간'으로 붙여 써야 합니다.").build(),

    *rule().id("NNB_십수_붙여쓰기")
    .tag_form(Tag.수사, "십")
    .tag_form(Tag.관형사, "수").if_spaced()
    .forms(단위의존명사_FORMS).context()
    .msg("'십수 {form[2]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_등_띄어쓰기")
    .AND(tags({Tag.일반명사, Tag.의존명사, Tag.명사파생접미사, Tag.의존명사, Tag.명사형전성어미, Tag.대명사, Tag.알파벳}), NOT(tag_form(Tag.의존명사, "등")))
    .tag(Tag.닫는부호).opt()
    .tag_form(Tag.의존명사, "등").if_not_spaced()
    .msg("'{dform[0]} 등'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_대_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"사람"}))
    .form("대").if_not_spaced()
    .AND(tag(Tag.일반명사), forms({"사람"}))
    .msg("'{dform[0]} 대 {dform[2]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNB_제곱미터_붙여쓰기")
    .tag(Tag.숫자).context()
    .tag_form(Tag.일반명사, "제곱")
    .tag_form(Tag.의존명사, "미터").if_spaced()
    .msg("'제곱미터'로 붙여 써야 합니다.").build(),

    *rule().id("NNB_개_띄어쓰기")
    .tag(Tag.수사).context()
    .tag_form(Tag.명사파생접미사, "여")
    .tag_form(Tag.의존명사, "개").if_not_spaced()
    .msg("'개'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_터_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆯ텐데")
    .msg("'텐데'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNB_숫자_차_띄어쓰기")
    .tag(Tag.숫자)
    .tag(Tag.의존명사).if_not_spaced()
    .tag_form(Tag.의존명사, "차").if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 차'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNB_오른/왼_O_붙여쓰기")
    .AND(tag(Tag.관형사), forms({"오른", "왼"}))
    .AND(tag(Tag.의존명사), forms({"쪽"})).if_spaced()
    .msg("'{form[0]}{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
]

_NNG = [
    *rule().id("NNG_~어 주는_명사_띄어쓰기")
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "주").context()
    .tag_form(Tag.관형사형전성어미, "는")
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_대명사 뒤_띄어쓰기")
    .AND(tag(Tag.대명사), forms({"우리", "자기"}))
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_일반명사_ㄹ뒤_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .AND(tag(Tag.일반명사), NOT(form("지"))).if_not_spaced()
    .tag(Tag.관형격조사).context()
    .msg("'{dform[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사 이그저+일반명사+주격조사_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"}))
    .AND(tag(Tag.일반명사), NOT(form("날"))).if_not_spaced()
    .tag(Tag.주격조사).context()
    .msg("'{form[0]} {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_일반명사+명사파생접미사_ㄹ뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag(Tag.일반명사).if_not_spaced()
    .tag(Tag.명사파생접미사).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_용언+기 뒤_일반명사+동사파생접미사_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.명사형전성어미, "기")
    .tag(Tag.일반명사).if_not_spaced()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'{dform[1]}하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형격조사 뒤_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사}).context()
    .tag(Tag.관형격조사)
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사 수식을 받는 일반명사_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tags({Tag.일반명사, Tag.고유명사}).if_not_spaced()
    .tag(Tag.주격조사).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_동사파생접미사_관형사형전성어미_일반명사_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.동사파생접미사).context()
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.일반명사), NOT(forms({"지", "걸"}))).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사형전성어미_longer3_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.일반명사), longer(3)).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_관형사 뒤_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"여느", "한두", "두세", "서너", "온갖", "모든", "어떤", "그런", "이런", "저런", "몇몇"}))
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{form[0]} {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"계속", "보통", "조금", "원래", "먼저", "의외로", "지금", "진짜", "같이", "잘", "잠시", "몰래", "극히"}))
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNG_일반부사 뒤_띄어쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.일반부사, "원래")
        .tag_form(Tag.일반명사, "라면").if_not_spaced()
        .tags(TagGroup.용언).context()
        .tag(Tag.선어말어미).context()
        .tag_form(Tag.관형사형전성어미, "을").context().build(),
    
    *rule().id("NNG_접속조사 뒤_띄어쓰기")
    .tag(Tag.접속조사)
    .tag(Tag.일반명사).if_not_spaced()
    .tags(TagGroup.조사).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_목적격조사 뒤_띄어쓰기")
    .tag(Tag.목적격조사)
    .tag(Tag.일반명사).if_not_spaced()
    .tag(Tag.동사파생접미사).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_부사격조사 뒤_띄어쓰기")
    .AND(tag(Tag.부사격조사), forms({"으로", "에"}))
    .tag(Tag.일반명사).if_not_spaced()
    .tag(Tag.동사파생접미사).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_보조사 뒤_띄어쓰기")
    .tag_form(Tag.보조사, "까지")
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_연결어미 뒤_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"라는", "며"}))
    .AND(tag(Tag.일반명사), NOT(forms({"군"}))).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_연결어미 뒤_~에 있는_띄어쓰기")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "있").context()
    .tag_form(Tag.관형사형전성어미, "는")
    .tag(Tag.고유명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_숫자_년_명사_띄어쓰기")
    .tag(Tag.숫자)
    .tag_form(Tag.의존명사, "년")
    .AND(tag(Tag.일반명사), forms({"후", "뒤"})).if_not_spaced()
    .msg("'{dform[0]}년 {dform[2]}'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_날짜_숫자_전_띄어쓰기")
    .tag(Tag.숫자)
    .AND(tag(Tag.의존명사), forms(날짜_FORMS))
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .msg("'{dform[0]}{form[0]} 전'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_날짜_전_띄어쓰기")
    .AND(tag(Tag.일반명사), forms(날짜_FORMS))
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .msg("'{dform[0]}{form[0]} 전'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_날짜_여_전_띄어쓰기")
    .tag(Tag.숫자)
    .tag_form(Tag.명사파생접미사, "여")
    .AND(tag(Tag.의존명사), forms(날짜_FORMS))
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .msg("'{dform[0]}여 {form[0]} 전'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_몇 O 전_띄어쓰기")
    .tag_form(Tag.관형사, "몇").context()
    .tag(Tag.의존명사)
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .msg("'{dform[0]} 전'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_숫자_개_명사_띄어쓰기")
    .tag(Tag.숫자).context()
    .tag_form(Tag.의존명사, "개").if_not_spaced()
    .AND(tag(Tag.일반명사), NOT(forms({"고", "가량", "당"}))).if_not_spaced() # 똑같이 2개고~ 같은 패턴에서 오탐
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_숫자_단위의존명사_OO_띄어쓰기")
    .tag(Tag.숫자).context()
    .tags({Tag.의존명사, Tag.일반명사}).if_not_spaced()
    .AND(tag(Tag.일반명사), forms({"이상", "이하", "초과", "미만", "선"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
        *rule().id("NNG_숫자_단위의존명사_OO_띄어쓰기_SUP").sup_all()
        .tag(Tag.숫자).context()
        .tag_form(Tag.의존명사, "호")
        .tag_form(Tag.일반명사, "선").if_not_spaced().build(),

    *rule().id("NNG_숫자_통화단위_선_띄어쓰기")
    .tags({Tag.숫자, Tag.수사}).context()
    .forms(MONEY_DETERMINERS).context()
    .tag_form(Tag.일반명사, "선").if_not_spaced()
    .msg("'선'을 앞 말과 띄어 써야 합니다.")
    .detail("일정한 한계나 기준을 나타내는 '선'은 앞 말과 띄어 써야 합니다.\n예시: 주가가 5000포인트 선을 넘었습니다.").build(),

    *rule().id("NNG_숫자_단위알파벳_선_띄어쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.알파벳).context()
    .tag_form(Tag.일반명사, "선").if_not_spaced()
    .msg("'선'을 앞 말과 띄어 써야 합니다.")
    .detail("일정한 한계나 기준을 나타내는 '선'은 앞 말과 띄어 써야 합니다.\n예시: 주가가 5000포인트 선을 넘었습니다.").build(),

    *rule().id("NNG_숫자_단위_일반명사_띄어쓰기")
    .tag(Tag.숫자).context()
    .AND(tag(Tag.일반명사), forms(단위일반명사_FORMS))
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

        *rule().id("NNG_숫자_단위_일반명사_띄어쓰기_SUP").sup(2)
        .tag(Tag.숫자).context()
        .tag_form(Tag.일반명사, "인")
        .AND(tag(Tag.일반명사), forms({"조", "방", "승", "회"})).if_not_spaced().build(),

    *rule().id("NNG_퍼센테이지_뒤_띄어쓰기")
    .tag(Tag.숫자).context()
    .tag_form(Tag.기타특수문자, "%")
    .AND(tag(Tag.일반명사), NOT(form("가량"))).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_수사_시간_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.수사}), forms({"한", "두", "세", "네", "다섯", "여섯", "일곱", "여덟", "아홉", "열", "열두", "한두", "두세", "서너"}))
    .tag_form(Tag.일반명사, "시간").if_not_spaced()
    .msg("'{form[0]} 시간'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_시간_띄어쓰기")
    .tags(TagGroup.체언)
    .form("시간").if_not_spaced()
    .msg("'{dform[0]} 시간'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_수사_날_띄어쓰기")
    .AND(tag(Tag.수사), forms({"첫째", "둘째", "셋째", "넷째", "다섯째", "여섯째", "일곱째", "여덟째", "아홉째", "열째"}))
    .tag_form(Tag.일반명사, "날").if_not_spaced()
    .msg("'{form[0]} 날'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_~번째_날_띄어쓰기")
    .tag(Tag.수사).context()
    .tag(Tag.관형사).context()
    .tag_form(Tag.의존명사, "번").context()
    .tag_form(Tag.명사파생접미사, "째").context()
    .tag_form(Tag.일반명사, "날").if_not_spaced()
    .msg("'날'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_관형격조사뒤_띄어쓰기")
    .tags({Tag.대명사}).context()
    .tag(Tag.관형격조사).context()
    .AND(tag(Tag.일반명사), forms({"주위"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_부사격조사뒤_띄어쓰기")
    .tags({Tag.의존명사}).context()
    .tag(Tag.부사격조사)
    .tag(Tag.일반명사).if_not_spaced()
    .tag(Tag.동사파생접미사).context()
    .msg("'{dform[0]}'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_관형사형전성어미_일반명사_부사격조사_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.일반명사), NOT(forms({"지", "밖"}))).if_not_spaced()
    .tag(Tag.부사격조사).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_명사+적 뒤_띄어쓰기")
    .AND(tag(Tag.일반명사), longer(2)).context()
    .tag_form(Tag.명사파생접미사, "적")
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_형용사+게+일반명사+동사파생접미사_띄어쓰기")
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).context()
    .tag_form(Tag.연결어미, "게")
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_대명사+주격조사+일반명사+받다_띄어쓰기")
    .tag(Tag.대명사).context()
    .tag(Tag.명사파생접미사).context().opt()
    .tag(Tag.주격조사)
    .tag(Tag.일반명사).if_not_spaced()
    .tag_form(Tag.동사불규칙활용, "받").if_not_spaced().context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_OO간_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"자매", "형제", "모자", "부부", "부자", "모녀", "부녀"}))
    .tag_form(Tag.의존명사, "간").if_spaced()
    .msg("'{form[0]}간'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_OO거리_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"근심", "위안"}))
    .tag_form(Tag.의존명사, "거리").if_spaced()
    .msg("'{form[0]}거리'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_OO색_붙여쓰기")
    .AND(tags({Tag.형용사, Tag.형용사규칙활용}), forms(색상_ADJ_FORMS))
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "은"}))
    .tag_form(Tag.일반명사, "색").if_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}))색\'으로 붙여 써야 합니다.').build(),

    *rule().id("NNG_이/그날_붙여쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그"}))
    .tag_form(Tag.일반명사, "날").if_spaced()
    .msg("'{form[0]}날'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_밖에도_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.관형사})
    .tag_form(Tag.일반명사, "밖").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.보조사, "도").context()
    .msg("'{dform[0]} 밖'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_밖에도_2_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.관형사})
    .tag_form(Tag.보조사, "밖에").if_not_spaced()
    .tag_form(Tag.보조사, "도").context()
    .msg("'{dform[0]} 밖'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_별것/거_붙여쓰기")
    .NOT(tag_form(Tag.일반명사, "별")).context()
    .NOT(OR(tag_form(Tag.부사격조사, "에"), tag_form(Tag.관형격조사, "의"))).context()
    .tag_form(Tag.관형사, "별")
    .AND(tag(Tag.의존명사), forms({"것", "거"})).if_spaced()
    .msg("'별다른 {form[1]}'batchim(\"이라\",\"라\")는 의미의 '별{form[1]}'batchim(\"은\",\"는\") 한 단어이므로 붙여 써야 합니다.").build(),

    *rule().id("NNG_별_의존명사_붙여쓰기")
    .tag_form(Tag.관형사, "별")
    .AND(tag(Tag.의존명사), forms({"수", "문제"})).if_spaced()
    .msg("'별다른 {form[1]}'batchim(\"이라\",\"라\")는 의미의 '{form[0]}{form[1]}'batchim(\"은\",\"는\") 한 단어이므로 붙여 써야 합니다.").build(),

    *rule().id("NNG_별_일반명사_붙여쓰기")
    .tag_form(Tag.관형사, "별")
    .AND(tag(Tag.일반명사), forms({"말씀", "생각", "걱정", "문제", "일"})).if_spaced()
    .msg("'별다른 {form[1]}'batchim(\"이라\",\"라\")는 의미의 '{form[0]}{form[1]}'batchim(\"은\",\"는\") 한 단어이므로 붙여 써야 합니다.").build(),

    *rule().id("NNG_별_일반명사_띄어쓰기")
    .tag_form(Tag.관형사, "별")
    .AND(tag(Tag.일반명사), forms({"탈", "차이", "뜻"})).if_not_spaced()
    .msg("'별 {dform[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_첫_일반명사_붙여쓰기")
    .tag_form(Tag.관형사, "첫")
    .AND(tag(Tag.일반명사), forms({"해", "날", "걸음", "판"})).if_spaced()
    .msg("'첫{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),

    *rule().id("NNG_첫_의존명사_붙여쓰기")
    .tag_form(Tag.관형사, "첫")
    .AND(tag(Tag.의존명사), forms({"판"})).if_spaced()
    .msg("'첫{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),

    *rule().id("NNG_첫발_붙여쓰기")
    .tag_form(Tag.관형사, "첫")
    .tag_form(Tag.일반명사, "발")
    .msg("'첫 발걸음'을 의미하는 경우, '첫발'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_첫_일반명사_띄어쓰기")
    .tag_form(Tag.관형사, "첫")
    .AND(tag(Tag.일반명사), forms({"등장", "대면", "단추", "만남", "문단", "무대"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\",\"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사 한_뒤_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .AND(tag(Tag.일반명사), forms({"때", "몫"})).if_spaced()
    .msg("'한{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_관형사 한_뒤_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .AND(tag(Tag.일반명사), forms({"수", "몸", "방울", "손", "손가락", "줄", "글자", "세트", "발", "칸", "조각", "갑", "라운드", "해", "턴"})).if_not_spaced()
    .msg("'한 {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사 한_O_부사격조사_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag(Tag.일반명사).if_not_spaced()
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'한 {dform[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

        *rule().id("NNG_관형사 한_O_부사격조사_띄어쓰기_SUPPRESS").sup_all()
        .tag_form(Tag.관형사, "한")
        .tag_form(Tag.일반명사, "마디").if_not_spaced()
        .tag_form(Tag.부사격조사, "로").context()
        .msg("'한 {dform[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사 한_한 O당_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag(Tag.의존명사).if_not_spaced()
    .tag_form(Tag.명사파생접미사, "당").context()
    .msg("'한 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사 한_한 O 더_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag(Tag.일반명사).if_not_spaced()
    .tag_form(Tag.일반부사, "더").context()
    .msg("'한 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_한순간_붙여쓰기")
    .AND(NOT(tag(Tag.일반명사)), NOT(tag_form(Tag.연결어미, "려고"))).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "순간").if_spaced()
    .tags({Tag.부사격조사, Tag.관형격조사, Tag.접속조사, Tag.보조사}).context()
    .msg("'한순간'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한쪽_붙여쓰기")
    .NOT(form("또는")).context()
    .NOT(form("또는")).context()
    .tag_form(Tag.관형사, "한")
    .AND(tag(Tag.의존명사), forms({"쪽"})).if_spaced()
    .msg("'한{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),

    *rule().id("NNG_한쪽_2_붙여쓰기")
    .tag_form(Tag.일반부사, "또는").context()
    .tag(Tag.일반명사)
    .tag_form(Tag.관형사, "한").if_not_spaced()
    .AND(tag(Tag.의존명사), forms({"쪽"})).if_spaced()
    .msg("'{dform[0]} 한쪽'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_한쪽_3_붙여쓰기")
    .tag_form(Tag.일반부사, "또는").context()
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tag(Tag.의존명사), forms({"쪽"})).if_spaced()
    .msg("'{dform[0]} 한쪽'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_한 편_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "편").if_not_spaced()
    .tag(Tag.관형격조사).context()
    .tag_form(Tag.일반명사, "이야기").context()
    .msg("'한 편'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_양쪽_붙여쓰기")
    .tag_form(Tag.관형사, "양")
    .tag_form(Tag.의존명사, "쪽").if_spaced()
    .msg("'두 개의 쪽'의 의미인 경우, '양쪽'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_한입_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "입").if_spaced()
    .NOT(tag_form(Tag.부사격조사, "으로")).context()
    .msg("'한 번 베어 무는 단위'를 나타내는 경우, '한입'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_한데_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .AND(tag(Tag.동사), forms({"묶", "모으", "합치"})).context()
    .msg("'한데'로 붙여 써야 합니다.")
    .detail("'한곳'을 의미하는 '한데'는 한 단어이므로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한곳_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "곳").if_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'한곳'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_한 자리_띄어쓰기")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "자리").if_not_spaced()
    .msg("'한 자리'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_이그저_일반명사_붙여쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"}))
    .AND(tag(Tag.일반명사), forms({"곳", "분"})).if_spaced()
    .msg("'{form[0]}{form[1]}'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_이그저_일반명사_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"}))
    .AND(tag(Tag.일반명사), forms({"새끼", "시절", "경우", "와중", "대신", "탓", "순간", "현상"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_이 새끼_띄어쓰기")
    .tag_form(Tag.수사, "이")
    .tag_form(Tag.일반명사, "새끼").if_not_spaced()
    .msg("'{dform[0]} {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_그_일반명사_띄어쓰기")
    .tag_form(Tag.관형사, "그")
    .AND(tag(Tag.일반명사), forms({"후", "자체", "틈"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_이_일반명사_띄어쓰기")
    .tag_form(Tag.관형사, "이")
    .AND(tag(Tag.일반명사), forms({"틈"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_n번째_뒤_명사_띄어쓰기")
    .tags({Tag.관형사, Tag.수사, Tag.숫자}).context()
    .tag_form(Tag.의존명사, "번").context()
    .tag_form(Tag.명사파생접미사, "째")
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_어느O_붙여쓰기")
    .tag_form(Tag.관형사, "어느")
    .forms({"새", "덧"}).if_spaced()
    .msg("'{form[0]}{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),

    *rule().id("NNG_온O_띄어쓰기")
    .tag_form(Tag.관형사, "온")
    .AND(tag(Tag.일반명사), forms({"힘", "정신"})).if_not_spaced()
    .msg("'온 {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_한밤중_붙여쓰기")
    .tag_form(Tag.체언접두사, "한")
    .tag_form(Tag.일반명사, "밤")
    .tag_form(Tag.의존명사, "중").if_spaced()
    .msg("'한밤중'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_빈방_붙여쓰기")
    .NOT(tags({Tag.일반부사, Tag.관형사형전성어미})).context()
    .AND(tags({Tag.동사, Tag.형용사}), form("비"))
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "방").if_spaced()
    .msg("'빈방'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_빈자리_붙여쓰기")
    .NOT(tags({Tag.일반부사})).context()
    .AND(tags({Tag.동사, Tag.형용사}), form("비"))
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "자리").if_spaced()
    .msg("'빈자리'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_죽을병_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미})).context()
    .tag_form(Tag.동사, "죽")
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.일반명사, "병").if_spaced()
    .msg("'죽을병'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_먼바다_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사})).context()
    .tag_form(Tag.형용사, "멀")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "바다").if_spaced()
    .msg("'먼바다'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_세상일_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사})).context()
    .tag_form(Tag.일반명사, "세상")
    .tag_form(Tag.일반명사, "일").if_spaced()
    .msg("'세상일'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_입조심_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사})).context()
    .tag_form(Tag.일반명사, "입")
    .tag_form(Tag.일반명사, "조심").if_spaced()
    .tag_form(Tag.동사파생접미사, "하")
    .msg("'입조심하다'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_군자금_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사})).context()
    .tag_form(Tag.일반명사, "군")
    .tag_form(Tag.일반명사, "자금").if_spaced()
    .msg("'군자금'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_예상외_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사})).context()
    .tag_form(Tag.일반명사, "예상")
    .tag_form(Tag.의존명사, "외").if_spaced()
    .msg("'예상외'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한마음_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사})).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "마음").if_spaced()
    .msg("'같은 마음'의 의미일 경우 '한마음'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_섬사람_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사, Tag.고유명사, Tag.일반명사})).context()
    .tag_form(Tag.일반명사, "섬")
    .tag_form(Tag.일반명사, "사람").if_spaced()
    .msg("'섬사람'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_약재료_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사, Tag.일반명사})).context()
    .tag_form(Tag.일반명사, "약")
    .tag_form(Tag.일반명사, "재료").if_spaced()
    .msg("'약재료'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_옛날이야기/옛날얘기_붙여쓰기")
    .NOT(tags({Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.목적격조사})).context()
    .tag_form(Tag.일반명사, "옛날")
    .AND(tag(Tag.일반명사), forms({"얘기", "이야기"})).if_spaced()
    .msg("'옛날{form[1]}'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_경_띄어쓰기")
    .tag(Tag.고유명사)
    .tag_form(Tag.일반명사, "경").if_not_spaced()
    .msg("작위를 나타내는 '경(卿)'은 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_짓_띄어쓰기")
    .any()
    .tag_form(Tag.일반명사, "짓").if_not_spaced()
    .msg("'짓'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_그중_붙여쓰기")
    .tag_form(Tag.관형사, "그")
    .tag_form(Tag.의존명사, "중").if_spaced()
    .msg("'그 가운데서'의 의미인 경우, '그중'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_네놈_붙여쓰기")
    .tag_form(Tag.대명사, "너")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.의존명사, "놈").if_spaced()
    .msg("'네놈'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한 사람_띄어쓰기")
    .tag_form(Tag.관형사, "단").context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "사람").if_not_spaced()
    .msg("'한 사람'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_한 사람_2_띄어쓰기")
    .tag_form(Tag.일반부사, "오직").context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "사람").if_not_spaced()
    .msg("'한 사람'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_단것_붙여쓰기")
    .NOT(tag_form(Tag.일반부사, "더")).context()
    .tag_form(Tag.형용사, "달")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tag(Tag.의존명사), forms({"것", "거"})).if_spaced()
    .msg("'단 음식'을 가리킬 때는 '단{form[2]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_단둘_붙여쓰기")
    .tag_form(Tag.관형사, "단")
    .tag_form(Tag.수사, "둘").if_spaced()
    .msg("'단둘'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_쓸데_붙여쓰기")
    .NOT(form("돈")).context()
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .msg("'쓸데'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_쓸데없다_붙여쓰기").rank(2)
    .NOT(form("돈")).context()
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .AND(tags({Tag.동사, Tag.형용사}), form("없"))
    .msg("'쓸데없다'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_쓸데없이_붙여쓰기").rank(2)
    .NOT(form("돈")).context()
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .tag_form(Tag.일반부사, "없이")
    .msg("'쓸데없이'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_온몸_붙여쓰기")
    .tag_form(Tag.관형사, "온")
    .tag_form(Tag.일반명사, "몸").if_spaced()
    .msg("'몸 전체'를 의미할 경우, '온몸'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_큰돈_붙여쓰기")
    .tag_form(Tag.형용사, "크")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "돈").if_spaced()
    .msg("'큰돈'으로 붙여 써야 합니다.").build(),
    
        *rule().id("NNG_큰돈_붙여쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.일반부사, "더").context()
        .tag_form(Tag.형용사, "크")
        .tag_form(Tag.관형사형전성어미, "ᆫ")
        .tag_form(Tag.일반명사, "돈").if_spaced().build(),

        *rule().id("NNG_큰돈_붙여쓰기_SUPPRESS_2").sup(2)
        .tag_form(Tag.일반명사, "부담").context()
        .tag(Tag.주격조사).context()
        .tag_form(Tag.형용사, "크")
        .tag_form(Tag.관형사형전성어미, "ᆫ")
        .tag_form(Tag.일반명사, "돈").if_spaced().build(),
    
    *rule().id("NNG_오른/왼_O_붙여쓰기")
    .AND(tag(Tag.관형사), forms({"오른", "왼"}))
    .AND(tag(Tag.일반명사), forms({"팔"})).if_spaced()
    .msg("'{form[0]}{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_덕_띄어쓰기")
    .tags({Tag.일반명사, Tag.대명사, Tag.고유명사, Tag.명사파생접미사, Tag.명사형전성어미})
    .tag_form(Tag.일반명사, "덕").if_not_spaced()
    .tags({Tag.보조사, Tag.부사격조사, Tag.주격조사, Tag.목적격조사, Tag.긍정지정사}).context()
    .msg("'{dform[0]} 덕'으로 띄어 써야 합니다.")
    .detail("'덕분'이라는 의미의 '덕'은 명사이므로 앞에 오는 명사와 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_날것_붙여쓰기")
    .tag_form(Tag.체언접두사, "날")
    .tag_form(Tag.의존명사, "것").if_spaced()
    .msg("'날것'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_쓴맛_붙여쓰기")
    .tag_form(Tag.형용사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "맛").if_spaced()
    .msg("'쓴맛'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_그동안_붙여쓰기")
    .tag_form(Tag.관형사, "그")
    .tag_form(Tag.일반명사, "동안").if_spaced()
    .msg("'그동안'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_내친김_붙여쓰기")
    .tag_form(Tag.동사, "내치")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "김").if_spaced()
    .msg("'내친김'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_아무것/거_붙여쓰기")
    .tag_form(Tag.관형사, "아무")
    .AND(tag(Tag.의존명사), forms({"것", "거"})).if_spaced()
    .msg("'아무{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),

    *rule().id("NNG_다음번_붙여쓰기")
    .tag_form(Tag.일반명사, "다음")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .msg("'다음번'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_바른말_붙여쓰기")
    .tag_form(Tag.형용사, "바르")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "말").if_spaced()
    .NOT(tag_form(Tag.동사, "쓰")).context()
    .msg("'직언'의 의미인 경우, '바른말'로 붙여 써야 합니다. '예쁜 말'의 의미인 경우 띄어 써 주세요.").build(),

    *rule().id("NNG_지난날_붙여쓰기")
    .tag_form(Tag.동사, "지나")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "날").if_spaced()
    .msg("'지난날'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_지난날_2_붙여쓰기")
    .tag_form(Tag.관형사, "지난")
    .tag_form(Tag.일반명사, "날").if_spaced()
    .msg("'지난날'로 붙여 써야 합니다.").build(),

        *rule().id("NNG_지난날_붙여쓰기_SUP").sup(2)
        .forms(날짜_FORMS)
        .tags({Tag.주격조사, Tag.보조사}).context()
        .tag_form(Tag.동사, "지나")
        .tag_form(Tag.관형사형전성어미, "ᆫ")
        .tag_form(Tag.일반명사, "날").if_spaced().build(),
    
    *rule().id("NNG_평상시_붙여쓰기")
    .tag_form(Tag.일반명사, "평상")
    .tag_form(Tag.의존명사, "시").if_spaced()
    .msg("'평상시'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_주요소_붙여쓰기")
        .AND(tags({Tag.관형사, Tag.체언접두사}), form("주"))
        .tag_form(Tag.일반명사, "요소").if_spaced()
        .msg("'주요소'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_주O_붙여쓰기")
    .tag_form(Tag.관형사, "주")
    .AND(tag(Tag.일반명사), forms({"목적"})).if_spaced()
    .msg("'주 {form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),

    *rule().id("NNG_주O_띄어쓰기")
    .tag_form(Tag.관형사, "주")
    .AND(tag(Tag.일반명사), forms({"무대", "임무"})).if_not_spaced()
    .msg("'주 {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_허튼짓_붙여쓰기")
    .tag_form(Tag.관형사, "허튼")
    .tag_form(Tag.일반명사, "짓").if_spaced()
    .msg("'허튼짓'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_미친놈_붙여쓰기")
    .tag_form(Tag.동사, "미치")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "놈").if_spaced()
    .msg("'미친놈'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_새출발_붙여쓰기")
    .tag_form(Tag.관형사, "새")
    .tag_form(Tag.일반명사, "출발").if_spaced()
    .msg("'새출발'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_깜찍발랄_붙여쓰기")
    .tag_form(Tag.어근, "깜찍")
    .tag_form(Tag.어근, "발랄").if_spaced()
    .msg("'깜찍발랄'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_소강상태_붙여쓰기")
    .form("소강")
    .tag_form(Tag.일반명사, "상태").if_spaced()
    .msg("'소강상태'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_자기소개_붙여쓰기")
    .form("자기")
    .tag_form(Tag.일반명사, "소개").if_spaced()
    .msg("'자기소개'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_이/그때_붙여쓰기")
    .AND(tag(Tag.관형사), forms({"그", "이"}))
    .tag_form(Tag.일반명사, "때").if_spaced()
    .msg("'{form[0]}때'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_난생처음_붙여쓰기")
    .tag_form(Tag.일반부사, "난생")
    .tag_form(Tag.일반명사, "처음").if_spaced()
    .msg("'난생처음'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_주도면밀_붙여쓰기")
    .tag_form(Tag.일반명사, "주도")
    .tag_form(Tag.어근, "면밀").if_spaced()
    .msg("'주도면밀'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_자기희생_붙여쓰기")
    .tag_form(Tag.대명사, "자기")
    .tag_form(Tag.일반명사, "희생").if_spaced()
    .msg("'자기희생'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_이 몸_띄어쓰기")
    .tag_form(Tag.관형사, "이")
    .tag_form(Tag.일반명사, "몸").if_not_spaced()
    .msg("'이 몸'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_좀 전_띄어쓰기")
    .tag_form(Tag.일반부사, "좀")
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .msg("'좀 전'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_먼 길_띄어쓰기")
    .tag_form(Tag.형용사, "멀")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "길").if_not_spaced()
    .msg("'먼 길'로 띄어 써야 합니다.").build(),
        
    *rule().id("NNG_딴 길_띄어쓰기")
    .tag_form(Tag.관형사, "딴")
    .tag_form(Tag.일반명사, "길").if_not_spaced()
    .msg("'딴 길'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_또 다른_띄어쓰기")
    .tag_form(Tag.일반부사, "또")
    .tag_form(Tag.관형사, "다른").if_not_spaced()
    .msg("'또 다른'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_다 함께_띄어쓰기")
    .tag_form(Tag.일반부사, "다")
    .tag_form(Tag.일반부사, "함께").if_not_spaced()
    .msg("'다 함께'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_제 발_띄어쓰기")
    .tag_form(Tag.대명사, "저")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.일반명사, "발").if_not_spaced()
    .msg("'자기의 발'의 의미인 경우, '제 발'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_현 위치_띄어쓰기")
    .tag_form(Tag.관형사, "현")
    .tag_form(Tag.일반명사, "위치").if_not_spaced()
    .msg("'현 위치'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_앓는 소리_띄어쓰기")
    .tag_form(Tag.동사, "앓")
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.일반명사, "소리").if_not_spaced()
    .msg("'앓는 소리'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_본척만척_붙여쓰기")
    .tag_form(Tag.동사, "보")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "척")
    .tag_form(Tag.동사, "말")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "척") # '본척만척'은 명사로 등록되어 있으므로 이렇게 분해된다면 띄어 쓴 것.
    .msg("'본척만척'으로 붙여 써야 합니다.").build(),    
    
    *rule().id("NNG_본체만체_붙여쓰기")
    .tag_form(Tag.동사, "보")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.동사, "말")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "체")# '본체만체'는 명사로 등록되어 있으므로 이렇게 분해된다면 띄어 쓴 것.
    .msg("'본체만체'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_먼 걸음_띄어쓰기")
    .tag_form(Tag.형용사, "멀")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "걸음").if_not_spaced()
    .msg("'먼 걸음'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_별 볼 일_띄어쓰기")
    .tag_form(Tag.관형사, "별")
    .tag_form(Tag.일반명사, "볼일")
    .msg("'별 볼 일'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_점_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.일반명사, "점").if_not_spaced()
    .msg("'점'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_당시_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사})
    .tag_form(Tag.일반명사, "당시").if_not_spaced()
    .msg("'{dform[0]} 당시'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_동안_띄어쓰기")
    .tags({Tag.일반명사, Tag.의존명사, Tag.관형사, Tag.관형사형전성어미, Tag.명사파생접미사, Tag.명사형전성어미, Tag.고유명사})
    .tag_form(Tag.일반명사, "동안").if_not_spaced()
    .msg("'{dform[0]} 동안'으로 띄어 써야 합니다.").build(),
    
        *rule().id("NNG_동안_띄어쓰기_SUPPRESS").sup_all()
        .tag_form(Tag.관형사, "그")
        .tag_form(Tag.일반명사, "동안").if_not_spaced()
        .build(),

    *rule().id("NNG_관형사_자리_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.일반명사}), forms(NUMBER_DETERMINERS - {"첫"}))
    .tag_form(Tag.일반명사, "자리").if_not_spaced()
    .NOT(form("수")).context()
    .msg("'{dform[0]} 자리'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사_자리_2_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.일반명사}), forms(NUMBER_DETERMINERS))
    .tag_form(Tag.일반명사, "자리").if_not_spaced()
    .form("수").if_spaced().context()
    .msg("'{dform[0]} 자리'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_관형사_자리_수_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.일반명사}), forms(NUMBER_DETERMINERS))
    .tag_form(Tag.일반명사, "자리").if_not_spaced()
    .form("수").if_not_spaced()
    .msg("'{dform[0]} 자리 수'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_O의_자리_수_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.일반명사, Tag.수사}), forms(NUMBER_DETERMINERS - {"첫"}))
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.일반명사, "자리").if_not_spaced()
    .form("수").if_not_spaced()
    .msg("'{dform[0]}의 자리 수'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_소수점_O째_자리_띄어쓰기")
    .tag_form(Tag.일반명사, "소수점").context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.수사)
    .tag_form(Tag.일반명사, "자리").if_not_spaced()
    .msg("'{dform[0]} 자리'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_한_잔_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "잔").if_not_spaced()
    .tag(Tag.목적격조사).context()
    .msg("'한 잔'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_살날_붙여쓰기")
    .tag_form(Tag.동사, "살")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "날").if_spaced()
    .msg("'앞으로 살게 될 날'의 의미인 경우, '살날'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_새 발의 피_띄어쓰기")
    .tag_form(Tag.일반명사, "새")
    .tag_form(Tag.일반명사, "발").if_not_spaced()
    .tag_form(Tag.관형격조사, "의").context()
    .tag_form(Tag.일반명사, "피").context()
    .msg("'새 발의 피'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_한통속_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "통속").if_spaced()
    .msg("'한통속'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_자기 자신_띄어쓰기")
    .tag_form(Tag.대명사, "자기")
    .tag_form(Tag.일반명사, "자신").if_not_spaced()
    .msg("'자기 자신'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_볼일_붙여쓰기")
    .tag_form(Tag.부사격조사, "한테").context()
    .tag_form(Tag.동사, "보")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "일").if_spaced()
    .msg("'볼일'로 붙여 써야 합니다.").build(), 

    *rule().id("NNG_어린 시절_띄어쓰기")
    .tag_form(Tag.형용사, "어리")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "시절").if_not_spaced()
    .msg("'어린 시절'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_어린아이_붙여쓰기")
    .NOT(form("게")).context()
    .tag_form(Tag.형용사, "어리")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "아이").if_spaced()
    .msg("'어린아이'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_지난번_붙여쓰기")
    .tag_form(Tag.동사, "지나")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .msg("'지난번'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_지난번_2_붙여쓰기")
    .tag_form(Tag.관형사, "지난")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .msg("'지난번'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_시간문제_붙여쓰기")
    .tags({Tag.보조사}).context()
    .tag_form(Tag.일반명사, "시간")
    .tag_form(Tag.일반명사, "문제").if_spaced()
    .msg("'시간문제'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_초읽기_붙여쓰기")
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("초"))
    .tag_form(Tag.동사, "읽").if_spaced()
    .tag_form(Tag.명사형전성어미, "기")
    .msg("'초읽기'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_개나 소나_띄어쓰기")
    .tag_form(Tag.일반명사, "개")
    .tag_form(Tag.보조사, "나")
    .tag_form(Tag.일반명사, "소").if_not_spaced()
    .tag_form(Tag.보조사, "나")
    .msg("'개나 소나'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_흰건반_붙여쓰기")
    .tag_form(Tag.형용사, "희")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "건반").if_spaced()
    .msg("'흰건반'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_검은건반_붙여쓰기")
    .tag_form(Tag.형용사, "검")
    .tag_form(Tag.관형사형전성어미, "은")
    .tag_form(Tag.일반명사, "건반").if_spaced()
    .msg("'검은건반'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_관형사아닌_물속_붙여쓰기")
    .NOT(tags({Tag.관형사형전성어미, Tag.관형사, Tag.일반명사})).context()
    .tag_form(Tag.일반명사, "물")
    .tag_form(Tag.일반명사, "속").if_spaced()
    .msg("'물속'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_손끝_붙여쓰기")
    .tag_form(Tag.일반명사, "손")
    .tag_form(Tag.일반명사, "끝").if_spaced()
    .NOT(tag_form(Tag.일반명사, "부분")).if_not_spaced().context()
    .msg("'손끝'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_초하룻날_붙여쓰기")
    .form("초")
    .tag_form(Tag.일반명사, "하룻")
    .tag_form(Tag.일반명사, "날")
    .msg("'초하룻날'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_깜짝_상자_띄어쓰기")
    .tag_form(Tag.일반부사, "깜짝")
    .tag_form(Tag.일반명사, "상자").if_not_spaced()
    .msg("'깜짝 상자'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_작중_붙여쓰기")
    .NOT(tags({Tag.일반명사, Tag.고유명사, Tag.명사파생접미사})).context()
    .tag_form(Tag.일반명사, "작")
    .tag_form(Tag.의존명사, "중").if_spaced()
    .msg("'작중'으로 붙여 써야 합니다.").build(),

        *rule().id("NNG_작중_붙여쓰기_SUPPASS").sup_all()
        .tag(Tag.숫자).context()
        .tag_form(Tag.의존명사, "부").context()
        .tag_form(Tag.일반명사, "작")
        .tag_form(Tag.의존명사, "중").if_spaced().build(),

    *rule().id("NNG_오래전_붙여쓰기")
    .tag_form(Tag.일반부사, "오래")
    .tag_form(Tag.일반명사, "전").if_spaced()
    .msg("'오래전'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_사실무근_붙여쓰기")
    .tag_form(Tag.일반명사, "사실")
    .tag_form(Tag.어근, "무근").if_spaced()
    .msg("'사실무근'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_식은땀_붙여쓰기")
    .tag_form(Tag.동사, "식")
    .tag_form(Tag.관형사형전성어미, "은")
    .tag_form(Tag.일반명사, "땀").if_spaced()
    .msg("'식은땀'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_매O_붙여쓰기")
    .tag_form(Tag.관형사, "매")
    .AND(tags({Tag.의존명사, Tag.일반명사}), forms({"회", "달"})).if_spaced()
    .msg("'매{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_더 이상_띄어쓰기")
    .tag_form(Tag.일반부사, "더")
    .tag_form(Tag.일반명사, "이상").if_not_spaced()
    .msg("'더 이상'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_하루아침_붙여쓰기")
    .tag_form(Tag.일반명사, "하루")
    .tag_form(Tag.일반명사, "아침").if_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'하루아침'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_전후_붙여쓰기")
    .tags(TagGroup.조사 | {Tag.일반명사} ).context()
    .tag_form(Tag.일반명사, "전")
    .tag_form(Tag.일반명사, "후").if_spaced()
    .msg("'전후'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_명사형전성어미_전_띄어쓰기")
    .tag(Tag.명사형전성어미)
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .msg("'전'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_정반대_붙여쓰기")
    .tag_form(Tag.체언접두사, "정")
    .tag_form(Tag.일반명사, "반대").if_spaced()
    .msg("'정반대'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_정중앙_붙여쓰기")
    .tag_form(Tag.일반명사, "정")
    .tag_form(Tag.일반명사, "중앙").if_spaced()
    .msg("'정중앙'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_수_날짜단위_붙여쓰기")
    .NOT(tag(Tag.수사)).context()
    .tag_form(Tag.관형사, "수")
    .AND(tag(Tag.의존명사), forms({"년", "개월"})).if_spaced()
    .msg("'수년'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_각지_붙여쓰기")
    .tag_form(Tag.관형사, "각")
    .tag_form(Tag.일반명사, "지").if_spaced()
    .msg("'각지(各地)'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_OO 이상으로_띄어쓰기")
    .any()
    .tag_form(Tag.일반명사, "이상").if_not_spaced()
    .tag_form(Tag.부사격조사, "으로").context()
    .msg("'이상'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_타국_붙여쓰기")
    .tag_form(Tag.관형사, "타")
    .tag_form(Tag.일반명사, "국").if_spaced()
    .tag_form(Tag.의존명사, "간").context()
    .msg("'타국'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_알은체_붙여쓰기")
    .tag_form(Tag.동사, "알")
    .tag_form(Tag.관형사형전성어미, "은")
    .tag_form(Tag.의존명사, "체").if_spaced()
    .msg("'알은체'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_비상시_붙여쓰기")
    .tag_form(Tag.일반명사, "비상")
    .tag_form(Tag.의존명사, "시").if_spaced()
    .msg("'긴급 상황'의 의미인 경우, '비상시(非常時)'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한가운데_붙여쓰기")
    .tag_form(Tag.체언접두사, "한")
    .tag_form(Tag.일반명사, "가운데").if_spaced()
    .msg("'한가운데'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한눈_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "눈").if_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "보").context()
    .tag_form(Tag.연결어미, "어도").context()
    .msg("'한눈'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_한눈_2_붙여쓰기")
    .tag_form(Tag.일반명사, "풍경").context()
    .any().opt().context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "눈").if_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'한눈'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_지구상_붙여쓰기")
    .tag_form(Tag.일반명사, "지구")
    .tag_form(Tag.의존명사, "상").if_spaced()
    .msg("'지구상'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_속뜻_붙여쓰기")
    .NOT(tag(Tag.일반명사)).context()
    .tag_form(Tag.일반명사, "속")
    .tag_form(Tag.일반명사, "뜻").if_spaced()
    .msg("'속뜻'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_가문비나무_붙여쓰기")
    .tag_form(Tag.일반명사, "가문비")
    .tag_form(Tag.일반명사, "나무").if_spaced()
    .msg("'가문비나무'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_손짓_붙여쓰기")
    .tag_form(Tag.일반명사, "손")
    .AND(tags({Tag.의존명사, Tag.일반명사}), form("짓")).if_spaced()
    .msg("'손짓'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_~거리_붙여쓰기")
    .tag_form(Tag.일반명사, "설거지")
    .tag_form(Tag.의존명사, "거리").if_spaced()
    .msg("'{form[0]}거리'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_맨주먹_붙여쓰기")
    .tag_form(Tag.체언접두사, "맨")
    .tag_form(Tag.일반명사, "주먹").if_spaced()
    .msg("'맨주먹'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_빈틈_붙여쓰기")
    .tag_form(Tag.동사, "비")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "틈").if_spaced()
    .msg("'빈틈'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_윗사람_붙여쓰기")
    .AND(tags({Tag.관형사, Tag.일반명사}), form("윗"))
    .tag_form(Tag.일반명사, "사람").if_spaced()
    .msg("'윗사람'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_부자 간_띄어쓰기")
    .tag(Tag.접속조사).context()
    .tag_form(Tag.일반명사, "부자간")
    .msg("'돈이 많은 사람'의 '부자'의 의미라면 '부자 간'으로 띄어 써야 합니다. '아버지와 아들 사이'라면 붙여 써야 합니다.").build(),

    *rule().id("NNG_칼등_띄어쓰기").rank(2)
    .tag_form(Tag.일반명사, "칼")
    .tag_form(Tag.의존명사, "등").if_not_spaced()
    .msg("'칼을 비롯한 물건'의 의미라면 '칼 등'으로 띄어 써야 합니다. '칼날 반대쪽'의 의미라면 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_새것_붙여쓰기")
    .tag_form(Tag.관형사, "새")
    .tag_form(Tag.의존명사, "거").if_spaced()
    .msg("'새로 나오거나 만든 것', '쓰지 않은 것', '낡지 않은 것'의 의미인 '새것'은 붙여 써야 합니다.").build(),

    *rule().id("NNG_longer2_밖_띄어쓰기")
    .AND(longer(2), tag(Tag.일반명사))
    .tag_form(Tag.일반명사, "밖").if_not_spaced()
    .msg("'{dform[0]} 밖'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_남 일_띄어쓰기")
    .tag_form(Tag.일반명사, "남일")
    .msg("'남의 일'의 의미인 경우, '남 일'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_허튼소리_붙여쓰기")
    .tag_form(Tag.관형사, "허튼")
    .tag_form(Tag.일반명사, "소리").if_spaced()
    .msg("'허튼소리'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_맨몸_붙여쓰기")
    .tag_form(Tag.체언접두사, "맨")
    .tag_form(Tag.일반명사, "몸").if_spaced()
    .msg("'맨몸'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_하나하나_붙여쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.명사파생접미사).opt().context()
    .tag_form(Tag.수사, "하나")
    .tag_form(Tag.수사, "하나").if_spaced()
    .tags(TagGroup.조사).context()
    .msg("'하나하나'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_헛것_붙여쓰기")
    .tag_form(Tag.체언접두사, "헛")
    .tag_form(Tag.의존명사, "것").if_spaced()
    .msg("'헛것'으로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_인간 말종_띄어쓰기")
    .tag_form(Tag.일반명사, "인간말종")
    .msg("'인간 말종'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_찬밥_붙여쓰기")
    .tag_form(Tag.형용사, "차")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "밥").if_spaced()
    .msg("'찬밥'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_최우선 순위_띄어쓰기")
    .form("최")
    .tag_form(Tag.일반명사, "우선순위").if_not_spaced()
    .msg("'최우선 순위'로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_앞뒤_붙여쓰기")
    .tag_form(Tag.일반명사, "앞")
    .tag_form(Tag.일반명사, "뒤").if_spaced()
    .msg("'앞뒤'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_쓴웃음_붙여쓰기")
    .tag_form(Tag.형용사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "웃음").if_spaced()
    .msg("'쓴웃음'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_본궤도_붙여쓰기")
    .tag_form(Tag.관형사, "본")
    .tag_form(Tag.일반명사, "궤도").if_spaced()
    .msg("'본궤도'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_안쪽_붙여쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.일반명사, "안")
    .tag_form(Tag.의존명사, "쪽").if_spaced()
    .msg("'안쪽'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_입가_붙여쓰기")
    .tag_form(Tag.일반명사, "입")
    .tag_form(Tag.일반명사, "가").if_spaced()
    .tags(TagGroup.조사).context()
    .msg("'입가'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_말실수_붙여쓰기")
    .tag_form(Tag.의존명사, "말")
    .tag_form(Tag.일반명사, "실수").if_spaced()
    .msg("'말실수'로 붙여 써야 합니다.").build(),

    *rule().id("NNG_진수성찬_붙여쓰기")
    .form("진수")
    .tag_form(Tag.일반명사, "성찬").if_spaced()
    .msg("'진수성찬'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_제명_붙여쓰기")
    .tag_form(Tag.대명사, "저")
    .tag_form(Tag.관형격조사, "의").if_overlapped()
    .tag_form(Tag.일반명사, "명").if_spaced()
    .tag_form(Tag.목적격조사, "을").context()
    .tag_form(Tag.일반부사, "다").context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'목숨'의 의미인 경우, '제명'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_앞말_붙여쓰기")
    .tag_form(Tag.일반명사, "앞")
    .tag_form(Tag.일반명사, "말").if_spaced()
    .tags({Tag.목적격조사, Tag.부사격조사}).context()
    .tag_form(Tag.동사, "따").context()
    .msg("'앞말'로 붙여 써야 합니다.").build(),
    
    *rule().id("NNG_게임오버_띄어쓰기")
    .tag_form(Tag.일반명사, "게임오버")
    .msg("'게임 오버'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_별수_붙여쓰기")
    .tag_form(Tag.관형사, "별")
    .tag_form(Tag.일반명사, "수").if_spaced()
    .tag(Tag.목적격조사).context()
    .tag(Tag.일반부사).context().opt()
    .tag_form(Tag.동사, "쓰").context()
    .msg("'별수'로 붙여 써야 합니다.").build(),
]

_NNG_SINGLE_WORDS = [
    *rule().id("NNG_SINGLE_알파벳숫자포함_체언_명사_띄어쓰기")
    .tags({Tag.일반명사, Tag.대명사, Tag.관형격조사, Tag.관형사형전성어미, Tag.알파벳, Tag.숫자, Tag.명사형전성어미})
    .AND(tag(Tag.일반명사), forms({"정도", "말", "경우", "기준", "도중", "근처", "포함", "우위", "탓", "덕분", "방법", "이전", "이후", "이외", "간격", "간극", "검댕", "대신", "중심", "계열", "내음", "멸망", "직후", "직전", "입장", "건너", "일행", "종료", "대상", "부근", "즉시"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_체언_명사_띄어쓰기")
    .tags({Tag.일반명사, Tag.대명사, Tag.관형격조사, Tag.관형사형전성어미, Tag.명사형전성어미})
    .AND(tag(Tag.일반명사), forms({"편", "주제"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_일반/의존명사 뒤_띄어쓰기")
    .tags({Tag.일반명사, Tag.의존명사})
    .AND(tag(Tag.일반명사), forms({"후", "뒤", "시절", "비용", "자체", "투혼", "고증", "심의", "겨냥", "건", "여부", "관리", "차림", "불가", "직전", "수준", "단위", "분간", "인물", "주위", "주변", "방향", "각지", "정도", "바람", "아래", "사이", "박살"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_의존명사 뒤_띄어쓰기")
    .tag(Tag.의존명사)
    .AND(tag(Tag.일반명사), forms({"곡"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_일반/고유명사 뒤_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사})
    .tag_form(Tag.닫는부호, "'").opt()
    .AND(tag(Tag.일반명사), forms({"더미", "밀착", "능력", "인플레", "초반", "후반", "가능", "무리", "테러", "맵", "관련", "직속", "위주", "이전", "이후", "이외", "눈꺼풀", "감축", "일행", "방향"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_관형사형전성어미 뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.일반명사), forms({"생선", "뒤", "정도", "경우", "방향", "거리", "눈치", "곳", "필요", "상태", "사이", "장면", "후", "이상", "기세", "돈", "구간", "시청자", "사람", "기능", "데미지", "대미지", "자리", "그림", "일", "와중", "게임", "규모", "곡", "대상", "나이", "차림", "죽", "각지", "시간", "상사", "부하", "존재", "음식", "마음", "반면", "등급", "수준", "팀", "다음", "지역", "순간", "색", "상대", "공명", "모양", "문서"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_관형사형전성어미 ㄹ 뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"을", "ᆯ"}))
    .AND(tag(Tag.일반명사), forms({"경우", "당시", "일", "정도", "날"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_관형사형전성어미 ㄴ 뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"은", "ᆫ", "는"}))
    .AND(tag(Tag.일반명사), forms({"꼴", "층", "어른", "어르신", "데미지", "대미지", "날", "한", "몸", "입", "산", "결"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_관형사형전성어미 은/는 뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"은", "는"}))
    .AND(tag(Tag.일반명사), forms({"밤"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_관형격조사 의 뒤_띄어쓰기")
    .tag_form(Tag.관형격조사, "의")
    .AND(tag(Tag.일반명사), forms({"몫", "방향"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_명사파생접미사 뒤_띄어쓰기")
    .tag(Tag.명사파생접미사)
    .AND(tag(Tag.일반명사), forms({"앞"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_숫자/알파벳 뒤_띄어쓰기")
    .tags({Tag.숫자, Tag.알파벳})
    .AND(tag(Tag.일반명사), forms({"이상", "이하", "미만", "초과", "아래", "이전", "이후", "감소", "증가", "표시", "콘텐츠", "값", "구도", "시절"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_관형사 뒤_띄어쓰기")
    .tag(Tag.관형사)
    .AND(tag(Tag.일반명사), forms({"콘텐츠", "기간", "병", "팀", "바람", "동강", "방향", "칸", "글자", "곳", "곡"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_수사 뒤_띄어쓰기")
    .tag(Tag.수사)
    .AND(tag(Tag.일반명사), forms({"오빠", "언니", "할머니", "할아버지", "배"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_숫자 수사 뒤_일반명사_띄어쓰기")
    .AND(tags({Tag.관형사, Tag.수사}), forms(NUMBER_DETERMINERS | {"한"}))
    .AND(tag(Tag.일반명사), forms({"종류"})).if_not_spaced()
    .msg("'{dform[0]} {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_SINGLE_뒤의 명사를 띄어 써야 하는 일반명사_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"그날", "해당", "다음", "원래", "진짜", "가짜", "거짓", "처음", "일정", "주위", "한참", "어제", "각종", "이번", "아까", "일부"} | 색상_NOUNS))
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{form[0]} {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_명사+OO+에_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.일반명사), forms({"위", "아래", "옆"})).if_not_spaced()
    .AND(tag(Tag.부사격조사), forms({"에", "에서"})).context()
    .msg("'{dform[0]} {form[0]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_뭐_띄어쓰기")
    .NOT(tags({Tag.여는부호, Tag.줄임표, Tag.닫는부호, Tag.종결부호, Tag.기타특수문자}))
    .tag_form(Tag.대명사, "뭐").if_not_spaced()
    .msg("'뭐'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_후_띄어쓰기")
    .tag_form(Tag.일반부사, "잠시")
    .tag_form(Tag.일반명사, "후").if_not_spaced()
    .msg("'잠시 후'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_면_띄어쓰기")
    .tags({Tag.일반명사, Tag.명사파생접미사})
    .tag_form(Tag.일반명사, "면").if_not_spaced()
    .msg("'{dform[0]} 면(面)'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_곡_붙여쓰기")
    .forms({"테마", "엔딩", "오프닝", "댄스", "수록", "타이틀"})
    .tag_form(Tag.일반명사, "곡").if_spaced()
    .msg("'{form[0]}곡'으로 붙여 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_때_띄어쓰기")
    .NOT(form("쓰")).context()
    .tags({Tag.일반명사, Tag.대명사, Tag.관형격조사, Tag.관형사형전성어미, Tag.알파벳, Tag.숫자, Tag.명사형전성어미})
    .tag_form(Tag.일반명사, "때").if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\",\"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_SINGLE_안_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "안").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'{dform[0]} 안'으로 띄어 써야 합니다.").build(),
    
        *rule().id("NNG_SINGLE_안_띄어쓰기_SUP").sup_all()
        .tag_form(Tag.일반명사, "입")
        .tag_form(Tag.일반명사, "안").if_not_spaced().build(),
    
    *rule().id("NNG_SINGLE_속_띄어쓰기")
    .AND(tags({Tag.일반명사, Tag.고유명사, Tag.알파벳, Tag.숫자}), NOT(form("머리")))
    .tag_form(Tag.일반명사, "속").if_not_spaced()
    .msg("'{dform[0]} 속'으로 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_끝_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "끝").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'{dform[0]} 끝'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_SINGLE_날짜_자_띄어쓰기")
    .tag(Tag.숫자)
    .AND(tags({Tag.의존명사, Tag.일반명사}), forms({"년", "세기", "월", "일", "시", "분", "초"}))
    .tag_form(Tag.일반명사, "자").if_not_spaced()
    .msg("'{dform[0]}{form[0]} 자'로 띄어 써야 합니다.").build(),

    *rule().id("NNG_SINGLE_날짜_일자_띄어쓰기")
    .tag(Tag.숫자)
    .tag_form(Tag.일반명사, "일자")
    .msg("'{dform[0]}일 자'로 띄어 써야 합니다.").build(),
]

_NNG_NNG = [
    *rule()
    .AND(tag(Tag.일반명사), forms({"글자", "소지"}))
    .tag_form(Tag.일반명사, "수").if_not_spaced()
    .msg("'{form[0]} 수'로 띄어 써야 합니다.").build(),
    
    *rule()
    .AND(tag(Tag.일반명사), forms({"인원", "상당", "과반", "번지"}))
    .tag_form(Tag.일반명사, "수").if_spaced()
    .msg("'{form[0]}수'로 붙여 써야 합니다.").build(),
    
    *rule()
    .AND(tag(Tag.일반명사), forms({"활용"}))
    .tag_form(Tag.일반명사, "법").if_spaced()
    .msg("'{form[0]}법'으로 붙여 써야 합니다.").build(),
    
    *rule()
    .AND(tag(Tag.일반명사), forms({"울음", "웃음", "노랫", "물"}))
    .tag_form(Tag.일반명사, "소리").if_spaced()
    .msg("'{form[0]}소리'로 붙여 써야 합니다.").build(),

    *rule()
    .AND(tag(Tag.일반명사), forms({"배신", "자살", "월권", "부정", "기만"}))
    .tag_form(Tag.일반명사, "행위").if_spaced()
    .msg("'{form[0]}행위'로 붙여 써야 합니다.").build(),

    *rule()
    .AND(tag(Tag.일반명사), forms({"여자", "남자"}))
    .AND(tag(Tag.일반명사), forms({"아이", "애"})).if_spaced()
    .msg("'{form[0]}{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),
    
    *rule()
    .tag_form(Tag.일반명사, "주인")
    .AND(tag(Tag.일반명사), forms({"아저씨", "아주머니", "아줌마"})).if_spaced()
    .msg("'주인{form[1]}'로 붙여 써야 합니다.").build(),
    
    *rule()
    .AND(tag(Tag.일반명사), forms({"해적", "형사"}))
    .tag_form(Tag.일반명사, "혼").if_not_spaced()
    .msg("'{form[0]} 혼'으로 띄어 써야 합니다.").build(),
    
    *rule().id("NNG_NNG_시간제한_붙여쓰기")
    .NOT(tag(Tag.일반명사)).context()
    .tag_form(Tag.일반명사, "시간")
    .tag_form(Tag.일반명사, "제한").if_spaced()
    .msg("'시간제한'으로 붙여 써야 합니다.").build(),
    
    # 붙여 써야 하는 것
    *NNG_and_NNG("산", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("몸", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("품", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("눈", "앞", SpacingRule.ATTACHED, "'시야'의 의미인 경우 '눈앞'으로 붙여 써야 합니다. '눈(雪) 앞'인 경우는 띄어 써야 합니다."),
    *NNG_and_NNG("코", "앞", SpacingRule.ATTACHED, "'아주 가까운 거리'의 의미인 경우 '코앞'으로 붙여 써야 합니다. '코의 앞'인 경우는 띄어 써야 합니다."),
    *NNG_and_NNG("창", "밖", SpacingRule.ATTACHED),
    *NNG_and_NNG("문", "밖", SpacingRule.ATTACHED),
    *NNG_and_NNG("뜻", "밖", SpacingRule.ATTACHED),
    *NNG_and_NNG("소", "머리", SpacingRule.ATTACHED),
    *NNG_and_NNG("마음", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("점심", "때", SpacingRule.ATTACHED),
    *NNG_and_NNG("단벌", "옷", SpacingRule.ATTACHED),
    *NNG_and_NNG("끝", "부분", SpacingRule.ATTACHED),
    *NNG_and_NNG("대역", "죄인", SpacingRule.ATTACHED),
    *NNG_and_NNG("유리", "구슬", SpacingRule.ATTACHED),
    *NNG_and_NNG("구급", "상자", SpacingRule.ATTACHED),
    *NNG_and_NNG("영화", "배우", SpacingRule.ATTACHED),
    *NNG_and_NNG("얼굴", "도장", SpacingRule.ATTACHED),
    *NNG_and_NNG("단골", "손님", SpacingRule.ATTACHED),
    *NNG_and_NNG("바깥", "세상", SpacingRule.ATTACHED),
    *NNG_and_NNG("결사", "반대", SpacingRule.ATTACHED),
    *NNG_and_NNG("어미", "벌레", SpacingRule.ATTACHED),
    *NNG_and_NNG("인간", "관계", SpacingRule.ATTACHED),
    *NNG_and_NNG("민간", "전승", SpacingRule.ATTACHED),
    *NNG_and_NNG("민간", "요법", SpacingRule.ATTACHED),
    *NNG_and_NNG("에덴", "동산", SpacingRule.ATTACHED),
    *NNG_and_NNG("정체", "불명", SpacingRule.ATTACHED),
    *NNG_and_NNG("황소", "고집", SpacingRule.ATTACHED),
    *NNG_and_NNG("예행", "연습", SpacingRule.ATTACHED),
    *NNG_and_NNG("기념", "사진", SpacingRule.ATTACHED),
    *NNG_and_NNG("자연", "경관", SpacingRule.ATTACHED),
    *NNG_and_NNG("자연", "재해", SpacingRule.ATTACHED),
    *NNG_and_NNG("공중", "분해", SpacingRule.ATTACHED),
    *NNG_and_NNG("선제", "공격", SpacingRule.ATTACHED),
    *NNG_and_NNG("국가", "시험", SpacingRule.ATTACHED),
    *NNG_and_NNG("고래", "수염", SpacingRule.ATTACHED),
    *NNG_and_NNG("뒷", "이야기", SpacingRule.ATTACHED),
    *NNG_and_NNG("세대", "교체", SpacingRule.ATTACHED),
    *NNG_and_NNG("밀짚", "모자", SpacingRule.ATTACHED),
    *NNG_and_NNG("갈고리", "발톱", SpacingRule.ATTACHED),
    *NNG_and_NNG("하루", "이틀", SpacingRule.ATTACHED),
    *NNG_and_NNG("말", "버릇", SpacingRule.ATTACHED),
    *NNG_and_NNG("술", "버릇", SpacingRule.ATTACHED),
    *NNG_and_NNG("정리", "정돈", SpacingRule.ATTACHED),
    *NNG_and_NNG("물결", "무늬", SpacingRule.ATTACHED),
    *NNG_and_NNG("수건", "걸이", SpacingRule.ATTACHED),
    *NNG_and_NNG("휴지", "걸이", SpacingRule.ATTACHED),
    *NNG_and_NNG("입", "안", SpacingRule.ATTACHED),
    *NNG_and_NNG("의사", "소통", SpacingRule.ATTACHED),
    *NNG_and_NNG("발", "뒤꿈치", SpacingRule.ATTACHED),
    *NNG_and_NNG("기념", "주화", SpacingRule.ATTACHED),
    *NNG_and_NNG("귤", "껍질", SpacingRule.ATTACHED),
    *NNG_and_NNG("중간", "중간", SpacingRule.ATTACHED),
    *NNG_and_NNG("가공", "식품", SpacingRule.ATTACHED),
    *NNG_and_NNG("혼수", "상태", SpacingRule.ATTACHED),
    *NNG_and_NNG("뱃", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("기정", "사실", SpacingRule.ATTACHED),
    *NNG_and_NNG("점심", "시간", SpacingRule.ATTACHED),
    *NNG_and_NNG("숲", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("장기", "자랑", SpacingRule.ATTACHED),
    *NNG_and_NNG("의문", "점", SpacingRule.ATTACHED),
    *NNG_and_NNG("와인", "잔", SpacingRule.ATTACHED),
    *NNG_and_NNG("마음", "고생", SpacingRule.ATTACHED),
    *NNG_and_NNG("시한", "폭탄", SpacingRule.ATTACHED),
    *NNG_and_NNG("피", "비린내", SpacingRule.ATTACHED),
    *NNG_and_NNG("고리", "대금", SpacingRule.ATTACHED),
    *NNG_and_NNG("잉꼬", "부부", SpacingRule.ATTACHED, "'금슬 좋은 부부'의 비유적 표현인 경우, '잉꼬부부'로 붙여 써야 합니다."),
    *NNG_and_NNG("말", "실수", SpacingRule.ATTACHED),
    *NNG_and_NNG("공공", "장소", SpacingRule.ATTACHED),
    *NNG_and_NNG("사고", "방식", SpacingRule.ATTACHED),
    *NNG_and_NNG("뒷", "수습", SpacingRule.ATTACHED),
    *NNG_and_NNG("발", "밑", SpacingRule.ATTACHED),
    *NNG_and_NNG("겉", "모습", SpacingRule.ATTACHED),
    *NNG_and_NNG("골목", "길", SpacingRule.ATTACHED),
    *NNG_and_NNG("등장", "인물", SpacingRule.ATTACHED),
    *NNG_and_NNG("빗", "속", SpacingRule.ATTACHED, "'비 오는 가운데'의 의미인 경우, '빗속'으로 붙여 써야 합니다."),
    *NNG_and_NNG("머릿", "속", SpacingRule.ATTACHED),
    *NNG_and_NNG("밤", "이슬", SpacingRule.ATTACHED),
    *NNG_and_NNG("위험", "인물", SpacingRule.ATTACHED),
    *NNG_and_NNG("나무", "늘보", SpacingRule.ATTACHED),
    *NNG_and_NNG("자갈", "길", SpacingRule.ATTACHED),
    *NNG_and_NNG("철천지", "원수", SpacingRule.ATTACHED),
    *NNG_and_NNG("미주알", "고주알", SpacingRule.ATTACHED),
    *NNG_and_NNG("돈", "맛", SpacingRule.ATTACHED),
    
    # 띄어 써야 하는 것
    *NNG_and_NNG("수정", "구슬", SpacingRule.SPACED),
    *NNG_and_NNG("작동", "정지", SpacingRule.SPACED),
    *NNG_and_NNG("남", "일", SpacingRule.SPACED),
    *NNG_and_NNG("땅", "밑", SpacingRule.SPACED),
    *NNG_and_NNG("입", "밖", SpacingRule.SPACED),
    *NNG_and_NNG("털", "뭉치", SpacingRule.SPACED), 
    *NNG_and_NNG("인형", "옷", SpacingRule.SPACED),
    *NNG_and_NNG("인형", "탈", SpacingRule.SPACED),
    *NNG_and_NNG("뒷", "내용", SpacingRule.SPACED),
    *NNG_and_NNG("몸", "상태", SpacingRule.SPACED),
    *NNG_and_NNG("역사", "속", SpacingRule.SPACED),
    *NNG_and_NNG("얼마", "전", SpacingRule.SPACED),
    *NNG_and_NNG("공짜", "밥", SpacingRule.SPACED),
    *NNG_and_NNG("오늘", "밤", SpacingRule.SPACED),
    *NNG_and_NNG("예상", "밖", SpacingRule.SPACED),
    *NNG_and_NNG("술", "냄새", SpacingRule.SPACED),
    *NNG_and_NNG("힘", "조절", SpacingRule.SPACED),
    *NNG_and_NNG("천둥", "번개", SpacingRule.SPACED),
    *NNG_and_NNG("행동", "불능", SpacingRule.SPACED),
    *NNG_and_NNG("감사", "인사", SpacingRule.SPACED),
    *NNG_and_NNG("무단", "전재", SpacingRule.SPACED),
    *NNG_and_NNG("애로", "사항", SpacingRule.SPACED),
    *NNG_and_NNG("사건", "사고", SpacingRule.SPACED),
    *NNG_and_NNG("전체", "화면", SpacingRule.SPACED),
    *NNG_and_NNG("재기", "불능", SpacingRule.SPACED),
    *NNG_and_NNG("심신", "피폐", SpacingRule.SPACED),
    *NNG_and_NNG("사리", "분별", SpacingRule.SPACED),
    *NNG_and_NNG("천지", "차이", SpacingRule.SPACED),
    *NNG_and_NNG("출입", "금지", SpacingRule.SPACED),
    *NNG_and_NNG("무사", "수행", SpacingRule.SPACED),
    *NNG_and_NNG("기분", "전환", SpacingRule.SPACED),
    *NNG_and_NNG("책임", "회피", SpacingRule.SPACED),
    *NNG_and_NNG("한판", "승부", SpacingRule.SPACED),
    *NNG_and_NNG("시간", "낭비", SpacingRule.SPACED),
    *NNG_and_NNG("돈", "낭비", SpacingRule.SPACED),
    *NNG_and_NNG("일장", "연설", SpacingRule.SPACED),
    *NNG_and_NNG("아기", "고양이", SpacingRule.SPACED),
    *NNG_and_NNG("여자", "친구", SpacingRule.SPACED),
    *NNG_and_NNG("남자", "친구", SpacingRule.SPACED),
    *NNG_and_NNG("정신", "건강", SpacingRule.SPACED),
    *NNG_and_NNG("제조", "연도", SpacingRule.SPACED),
    *NNG_and_NNG("잠금", "해제", SpacingRule.SPACED),
    *NNG_and_NNG("자살", "사건", SpacingRule.SPACED),
    *NNG_and_NNG("타살", "사건", SpacingRule.SPACED),
    *NNG_and_NNG("비밀", "병기", SpacingRule.SPACED),
    *NNG_and_NNG("개체", "수", SpacingRule.SPACED),
    *NNG_and_NNG("중간", "부분", SpacingRule.SPACED),
    *NNG_and_NNG("진행", "과정", SpacingRule.SPACED),
    *NNG_and_NNG("음반", "매장", SpacingRule.SPACED),
    *NNG_and_NNG("일등", "공신", SpacingRule.SPACED),
    *NNG_and_NNG("수제", "비누", SpacingRule.SPACED),
    *NNG_and_NNG("영업", "정리", SpacingRule.SPACED),
    *NNG_and_NNG("탈출", "시도", SpacingRule.SPACED),
    *NNG_and_NNG("주변", "지역", SpacingRule.SPACED),
    *NNG_and_NNG("기술", "부채", SpacingRule.SPACED),
    *NNG_and_NNG("직장", "생활", SpacingRule.SPACED),
    *NNG_and_NNG("보물", "상자", SpacingRule.SPACED),
    *NNG_and_NNG("보물", "지도", SpacingRule.SPACED),
    *NNG_and_NNG("하루", "종일", SpacingRule.SPACED),
    *NNG_and_NNG("정식", "채용", SpacingRule.SPACED),
    *NNG_and_NNG("상당", "부분", SpacingRule.SPACED),
    *NNG_and_NNG("구제", "불능", SpacingRule.SPACED),
    *NNG_and_NNG("인간", "불신", SpacingRule.SPACED),
    *NNG_and_NNG("최종", "결전", SpacingRule.SPACED),
    *NNG_and_NNG("이성", "경험", SpacingRule.SPACED),
    *NNG_and_NNG("몸", "안", SpacingRule.SPACED),
    *NNG_and_NNG("품", "안", SpacingRule.SPACED),
    *NNG_and_NNG("옆", "동네", SpacingRule.SPACED),
    *NNG_and_NNG("전통", "음식", SpacingRule.SPACED),
    *NNG_and_NNG("전통", "요소", SpacingRule.SPACED),
    *NNG_and_NNG("도박", "빚", SpacingRule.SPACED),
    *NNG_and_NNG("시작", "전", SpacingRule.SPACED),
    *NNG_and_NNG("종료", "전", SpacingRule.SPACED),
    *NNG_and_NNG("기본", "상태", SpacingRule.SPACED),
    *NNG_and_NNG("권력", "다툼", SpacingRule.SPACED),
    *NNG_and_NNG("앞", "번호", SpacingRule.SPACED),
    *NNG_and_NNG("근무", "태만", SpacingRule.SPACED),
    *NNG_and_NNG("생쥐", "꼴", SpacingRule.SPACED),
    *NNG_and_NNG("머리", "위", SpacingRule.SPACED),
    *NNG_and_NNG("머리카락", "색", SpacingRule.SPACED),
    *NNG_and_NNG("나이", "차", SpacingRule.SPACED),
    *NNG_and_NNG("반", "아이", SpacingRule.SPACED),
    *NNG_and_NNG("주", "임무", SpacingRule.SPACED),
    *NNG_and_NNG("문", "앞", SpacingRule.SPACED),
]

_NP = [
    *rule().id("NP_어디_뒤_띄어쓰기")
    .tag_form(Tag.대명사, "어디")
    .tag(Tag.형용사).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("NP_대명사_주격조사뒤_띄어쓰기")
    .tag(Tag.대명사).context()
    .tag(Tag.주격조사)
    .tag_form(Tag.대명사, "누구").if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
]

_NR = [
    *rule().id("NR_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"고작", "꼴랑", "딱"}))
    .tag(Tag.수사).if_not_spaced()
    .msg("''{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NR_일반명사_하나_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.수사, "하나").if_not_spaced()
    .tags({Tag.주격조사, Tag.목적격조사, Tag.보조사, Tag.접속조사}).context()
    .msg("'하나'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NR_일반명사_하나_2_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"아들", "딸"}))
    .tag_form(Tag.수사, "하나").if_not_spaced()
    .msg("'하나'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NR_일반명사_하나_3_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.수사, "하나").if_not_spaced()
    .AND(tag(Tag.일반부사), forms({"안", "못"})).context()
    .msg("'하나'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NR_명사_하나_없다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.수사, "하나").if_not_spaced()
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).context()
    .msg("'하나'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("NR_수_수사_띄어쓰기")
    .tag_form(Tag.관형사, "수")
    .AND(tag(Tag.수사,), forms({"천", "십", "백", "만"})).if_spaced()
    .msg("'{form[1]}의 여러 배가 되는 수'의 의미인 경우, '{form[0]}{form[1]}'batchim(\"으로\",\"로\") 붙여 써야 합니다.").build(),

    *rule().id("NR_만에 하나_띄어쓰기")
    .tag_form(Tag.수사, "만")
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.수사, "하나").if_not_spaced()
    .msg("'만에 하나'로 띄어 써야 합니다.").build(),
    
    *rule().id("NR_몇십/백/천/만/조_붙여쓰기")
    .form("몇")
    .AND(tag(Tag.수사), forms({"십", "백", "천", "만", "억", "조"})).if_spaced()
    .tag(Tag.의존명사).context()
    .msg("'몇{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NR_몇십/백/천/만/조_2_붙여쓰기")
    .form("몇")
    .AND(tag(Tag.수사), forms({"십", "백", "천", "만", "억", "조"})).if_spaced()
    .AND(tag(Tag.수사), forms({"십", "백", "천", "만", "억", "조"})).if_not_spaced().opt()
    .AND(tag(Tag.의존명사), forms(MONEY_DETERMINERS)).context()
    .msg("'몇{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NR_몇십/백/천/만/조_3_붙여쓰기")
    .tag_form(Tag.관형사, "몇")
    .AND(tag(Tag.수사), forms({"십", "백", "천", "만", "억", "조"})).if_spaced()
    .AND(tag(Tag.수사), forms({"십", "백", "천", "만", "억", "조"})).if_spaced()
    .AND(tag(Tag.의존명사), forms(MONEY_DETERMINERS)).context()
    .msg("'몇{form[1]}{form[2]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),

    *rule().id("NR_수O_붙여쓰기")
    .tag_form(Tag.관형사, "수")
    .AND(tag(Tag.수사), forms({"십", "백", "천", "만", "억", "조"}))
    .AND(tag(Tag.수사), forms({"만", "억", "조"})).if_spaced()
    .msg("'수{form[1]}{form[2]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),

    *rule().id("NR_수O_2_붙여쓰기")
    .AND(tag(Tag.수사), forms({"수십", "수백", "수천", "수만", "수억", "수조"}))
    .AND(tag(Tag.수사), forms({"만", "억", "조"})).if_spaced()
    .msg("'{form[0]}{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("NR_한둘_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.수사, "둘").if_spaced()
    .msg("'한둘'로 붙여 써야 합니다.").build(),

    *rule().id("NR_수O+수O_띄어쓰기")
    .AND(tag(Tag.수사), forms({"수십", "수백", "수천", "수만", "수억", "수조"}))
    .AND(tag(Tag.수사), forms({"수십", "수백", "수천", "수만", "수억", "수조"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("NR_관형사형전성어미 은 뒤_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "은")
    .AND(tag(Tag.수사), forms({"일"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("NR_몇몇_붙여쓰기")
    .tag_form(Tag.수사, "몇")
    .tag_form(Tag.수사, "몇").if_spaced()
    .msg("'몇몇'으로 붙여 써야 합니다.").build(),

    *rule().id("NR_열O_붙여쓰기")
    .tag_form(Tag.수사, "열")
    .forms({"한", "두", "세", "네", "다섯", "여섯", "일곱", "여덟", "아홉"}).if_spaced()
    .AND(tag(Tag.의존명사), forms(단위의존명사_FORMS | {"번"})).context()
    .msg("'열{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
]

_VERBS = [
    *rule().id("VERBS_대명사 뒤 용언_띄어쓰기")
    .AND(tag(Tag.대명사), forms({"어디", "여기", "이것", "저것", "그것"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VERBS_의존명사 뒤_띄어쓰기")
    .AND(tag(Tag.의존명사), forms({"줄", "수", "쯤", "번", "대로", "가량", "거", "월"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VERBS_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"미리", "많이", "꽉", "다시", "딱", "빨리", "대충", "깜짝", "같이", "훨씬", "이리", "저리", "먼저", "한번", "워낙에", "워낙", "가만히", "전혀", "매우", "잠깐", "펄쩍", "길이", "아니", "소홀히", "이쯤", "철저히", "자주", "지금", "왜", "직접", "그저", "멀리", "바로", "따로", "거의", "훅", "콕", "아예", "마구", "아무리", "혹시", "쭉", "새로", "가까이", "일부러", "사실", "그럭저럭", "진짜", "이제", "짧게", "길게", "두루", "질질", "툭툭", "똑같이", "물씬", "둥둥", "별로", "모두", "가장", "열심히", "좀", "언뜻", "꼭", "텅", "바로", "점점", "잔뜩", "쭉쭉", "탈탈", "혼자", "즉시", "몰래", "풀풀", "아까", "저리", "점차", "일찍", "조용히"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

        *rule().id("VERBS_일반부사 뒤_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.일반부사, "같이")
        .tag_form(Tag.동사, "하").if_not_spaced().build(),

    *rule().id("VERBS_접속조사 뒤_띄어쓰기")
    .AND(tag(Tag.접속조사), forms({"이나"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VERBS_보조사 뒤_띄어쓰기")
    .AND(tag(Tag.보조사), forms({"만", "밖에", "거나", "도", "부터", "ᆫ"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VERBS_연결어미 뒤_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"어야", "라고", "으러", "ᆫ다", "ᆫ다고", "다고"}))
    .AND(tags(TagGroup.용언), NOT(forms({"하"}))).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VERBS_연결어미 뒤 하 포함_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"어라", "ᆫ지라", "면", "ᆫ가", "다거나", "도록", "ᆫ다고", "으면"}))
    .AND(tags(TagGroup.용언), longer(1)).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

        *rule().id("VERBS_연결어미 뒤 하 포함_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.동사, "이러").context()
        .tag_form(Tag.연결어미, "어라").if_overlapped()
        .tag_form(Tag.동사, "저러").if_not_spaced().context()
        .tag_form(Tag.연결어미, "어라").if_overlapped().context().build(),

    *rule().id("VERBS_부사격조사 뒤_띄어쓰기")
    .AND(tag(Tag.부사격조사), forms({"으로"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VERBS_명사파생접미사 뒤_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사}).context()
    .AND(tag(Tag.명사파생접미사), forms({"들"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VERBS_~었다 뒤_띄어쓰기")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.연결어미, "다")
    .tags({Tag.보조용언, Tag.동사}).if_not_spaced()
    .tag(Tag.선어말어미).context().opt()
    .tag(Tag.연결어미).context()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VERBS_~면 O다_띄어쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.보조용언}).context()
    .tag_form(Tag.연결어미, "면")
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VERBS_그래 ~다_띄어쓰기")
    .tag_form(Tag.형용사규칙활용, "그렇").context()
    .tag_form(Tag.연결어미, "어")
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VERBS_그래 ~다_2_띄어쓰기")
    .tag_form(Tag.동사, "그러").context()
    .tag_form(Tag.연결어미, "어")
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),
]

_VV = [
    *rule().id("VV_용언+연결어미_뒤의 특정 동사_띄어쓰기")
    .tags(TagGroup.용언)
    .AND(tag(Tag.연결어미), forms({"어", "어다", "고"}))
    .AND(tags({Tag.동사, Tag.보조용언}), forms({"넣", "쓰", "나오", "먹", "지내", "죽이", "다니", "마시", "맞추", "맞", "뜨", "박", "퍼지", "살"})).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({form[0]}, "연결어미")) merge(({form[1]}, "동사"), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

        *rule().id("VV_용언+연결어미_뒤의 특정 동사_띄어쓰기_SUP").sup(2)
        .AND(tag(Tag.동사), form("몰"))
        .AND(tag(Tag.연결어미), forms("어"))
        .AND(tag(Tag.동사), forms({"넣"})).if_not_spaced().build(),

        *rule().id("VV_용언+연결어미_뒤의 특정 동사_띄어쓰기_SUP_2").sup(2)
        .AND(tag(Tag.동사), form("들"))
        .AND(tag(Tag.연결어미), forms("고"))
        .AND(tag(Tag.동사), forms({"나오"})).if_not_spaced().build(),

        *rule().id("VV_용언+연결어미_뒤의 특정 동사_띄어쓰기_SUP_3").sup(2)
        .AND(tag(Tag.동사), form("튀"))
        .AND(tag(Tag.연결어미), forms("어"))
        .AND(tag(Tag.동사), forms({"나오"})).if_not_spaced().build(),

    *rule().id("VV_연결어미 고_뒤의 동사_띄어쓰기")
    .tags(TagGroup.용언).context()
    .AND(tag(Tag.연결어미), forms({"고", "ᆫ다고"}))
    .AND(tag(Tag.동사), forms({"오", "보", "가", "치", "나서", "남", "닦"})).if_not_spaced()
    .msg('\'merge(({form[1]}, "동사"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("VV_연결어미 게_뒤의 동사_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "게")
    .AND(tag(Tag.동사), forms({"생기", "모르", "다가오", "구하", "이기", "식", "타"})).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({form[0]}, "연결어미")) merge(({form[1]}, "동사"), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),
    
    *rule().id("VV_연결어미 다_뒤의 동사_띄어쓰기")
    .tags(TagGroup.용언 | {Tag.선어말어미}).context()
    .tag_form(Tag.연결어미, "다")
    .AND(tag(Tag.동사), forms({"치", "버리"})).if_not_spaced()
    .msg('\'merge(({form[1]}, "동사"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("VV_연결어미 러_뒤의 동사_띄어쓰기")
    .tags(TagGroup.용언 | {Tag.선어말어미}).context()
    .tag_form(Tag.연결어미, "러")
    .AND(tag(Tag.동사), forms({"오", "가"})).if_not_spaced()
    .msg('\'merge(({form[1]}, "동사"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_체언 뒤_띄어쓰기")
    .tags(TagGroup.체언 | {Tag.숫자, Tag.알파벳})
    .AND(tag(Tag.동사), forms({"넘", "가지", "걸", "벌이", "가지", "놓"})).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_일반명사 뒤_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"사고", "파토", "파투", "처음", "충격", "총알", "정도"}))
    .tags({Tag.동사, Tag.동사파생접미사}).if_not_spaced()
    .msg("'{form[0]} merge(({dform[1]}, \"동사\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),

        *rule().id("VV_일반명사 뒤_띄어쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.일반명사, "사고")
        .tag_form(Tag.동사파생접미사, "하").if_not_spaced().build(),

    *rule().id("VV_일반명사 뒤의 특정 동사_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.동사), forms({"다녀오", "다니", "만나", "오", "맺", "모르", "들", "줄이", "지나", "섞이", "모이", "가", "울리", "돌", "뿌리", "잃", "차", "찍", "풀", "보이", "쓰", "따", "넘치", "살리", "건너", "주", "키우", "보내", "나오", "바치", "꼬이", "취하", "걸리", "던지", "흘리", "뿌리", "내리", "마시", "젖", "깨", "넘치", "붙", "빼", "붙이", "달리", "두르", "내", "끝나", "치", "팔", "망하", "벌개지", "갈", "신"})).if_not_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),
    
        *rule().id("VV_일반명사 뒤의 특정 동사_띄어쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.일반명사, "손")
        .tag_form(Tag.동사, "쓰").if_not_spaced().context().build(),

    *rule().id("VV_longer2_일반명사 뒤의 특정 동사_띄어쓰기")
    .AND(tag(Tag.일반명사), longer(2))
    .AND(tag(Tag.동사), forms({"타", "터지", "보"})).if_not_spaced()
    .msg("'{dform[0]} merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),

    *rule().id("VV_고유명사 뒤의 특정 동사_띄어쓰기")
    .tag(Tag.고유명사)
    .AND(tag(Tag.동사), forms({"신"})).if_not_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_longer2_고유명사 뒤의 특정 동사_띄어쓰기")
    .AND(tag(Tag.고유명사), longer(2))
    .AND(tag(Tag.동사), forms({"빼", "가"})).if_not_spaced()
    .msg("'{dform[0]} merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),

    *rule().id("VV-I_연결어미 뒤 띄어쓰기")
    .tag(Tag.연결어미)
    .AND(tag(Tag.동사규칙활용), forms({"묻", "짓"})).if_not_spaced()
    .msg('\'merge(({form[0]}, "동사규칙활용"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_I_일반명사 뒤_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.동사규칙활용), forms({"듣"})).if_not_spaced()
    .msg("'merge(({form[0]}, \"동사불규칙활용\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV-R_일반명사 뒤의 특정 동사_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.동사불규칙활용), forms({"잡", "입"})).if_not_spaced()
    .msg("'{dform[0]} merge(({form[0]}, \"동사불규칙활용\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),
   
    *rule().id("VV_의존명사_뒤의 특정 동사_띄어쓰기")
    .tag(Tag.의존명사)
    .AND(tag(Tag.동사), forms({"주", "보", "달리"})).if_not_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_보다_언듯+보다").rank(2)
    .tag_form(Tag.감탄사, "어").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "듯").if_not_spaced()
    .tag_form(Tag.동사, "보").if_not_spaced()
    .msg("'보다'를 앞 말과 띄어 써야 합니다.").build(),

    # ~이나 오분해 때문에 off
    # *rule().id("VV_주격조사 뒤_띄어쓰기")
    # .tags({Tag.일반명사, Tag.고유명사, Tag.대명사}).context()
    # .tag(Tag.주격조사).context()
    # .AND(tags({Tag.동사}), forms({"나"})).if_not_spaced()
    # .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
   
    *rule().id("VV_주격조사 뒤_선어말어미_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사}).context()
    .tag(Tag.주격조사)
    .AND(tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용}), NOT(form("이"))).if_not_spaced()
    .tag(Tag.선어말어미).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_목적격조사 뒤_띄어쓰기")
    .tag(Tag.목적격조사)
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용}).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_부사격조사 뒤_띄어쓰기")
    .tag(Tag.부사격조사)
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용}).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_관형사 뒤_띄어쓰기")
    .tag(Tag.관형사)
    .AND(tag(Tag.동사), forms({"맺", "갈"})).if_not_spaced()
    .msg("'{dform[0]} merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),

    *rule().id("VV_수사 뒤_띄어쓰기")
    .tag(Tag.수사)
    .AND(tag(Tag.동사), forms({"먹"})).if_not_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    # 합성동사 오탐 너무 많아서 off
    # *rule().id("VV_연결어미뒤_동사_띄어쓰기")
    # .tag(Tag.연결어미).context()
    # .AND(NOT(form("하")), tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용})).if_not_spaced()
    # .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_다고들_용언_띄어쓰기")
    .tag_form(Tag.연결어미, "다고").context()
    .tag_form(Tag.보조사, "들")
    .tags(TagGroup.용언).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_잘_뒤_띄어쓰기")
    .tag_form(Tag.일반부사, "잘")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}), NOT(forms({"하", "되", "생기", "빠지", "사", "살"}))).if_not_spaced()
    .msg('\'잘 merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

    *rule().id("VV_어찌 뒤_띄어쓰기")
    .tag_form(Tag.일반부사, "어찌")
    .AND(tags({Tag.동사, Tag.보조용언, Tag.형용사파생접미사}), NOT(forms({"하"}))).if_not_spaced()
    .msg('\'어찌 merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

        *rule().id("VV_어찌_뒤_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.일반부사, "어찌")
        .tag_form(Tag.동사, "어찌하").build(),

    *rule().id("VV_삼다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사, "삼").if_not_spaced()
    .msg("'{dform[0]} 삼다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_명사_당하다_띄어쓰기")
    .NOT(tags({Tag.일반명사, Tag.관형격조사, Tag.관형사형전성어미})).context()
    .AND(tag(Tag.일반명사), NOT(forms({"결국", "처음", "그동안", "전", "후", "사고"})))
    .tag_form(Tag.동사, "당하").if_spaced()
    .any().context()
    .NOT(tag_form(Tag.보조용언, "내")).context()
    .msg("'{dform[0]}당하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_명사_받다_띄어쓰기")
    .AND(NOT(tags({Tag.일반명사, Tag.관형격조사, Tag.관형사형전성어미})), forms({"손길"})).context()
    .tag(Tag.일반명사)
    .tag_form(Tag.동사불규칙활용, "받").if_spaced()
    .msg("'{dform[0]}받다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_이상/이하/미만/초과 뒤_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"이상", "이하", "미만", "초과"})).context()
    .AND(tags(TagGroup.용언), NOT(forms({"하", "되"}))).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_동사_관형사형전성어미_명사_하다_띄어쓰기")
    .tags({Tag.동사})
    .tag(Tag.관형사형전성어미)
    .tag(Tag.일반명사)
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]})) {dform[2]} 하다\'로 띄어 써야 합니다.').build(),
    
    *rule().id("VV_동사_명사형전성어미_하다_띄어쓰기")
    .tags({Tag.동사})
    .tag_form(Tag.명사형전성어미, "기")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]})) 하다\'로 띄어 써야 합니다.').build(),

    *rule().id("VV_형용사_관형사형전성어미_명사_하다_띄어쓰기")
    .AND(tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}), NOT(forms({"없", "있", "많"})))
    .tag(Tag.관형사형전성어미)
    .tag(Tag.일반명사)
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]})) {dform[2]} 하다\'로 띄어 써야 합니다.').build(),

    *rule().id("VV_관형사_O_하다_띄어쓰기")
    .tags({Tag.관형격조사, Tag.관형사, Tag.관형사형전성어미}).context()
    .AND(tag(Tag.일반명사), forms({"일", "말"}))
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 꾸미는 말이 있으므로 '{form[0]} 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_동사+보다_띄어쓰기")
    .AND(tag(Tag.동사불규칙활용), forms({"얕잡", "낮잡"}))
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .msg('\'merge(({form[0]}, "동사불규칙활용"), ("어", "연결어미")) 보다\'로 띄어 써야 합니다.').build(),

    *rule().id("VV_제 말 하다_띄어쓰기")
    .tag_form(Tag.대명사, "저").context()
    .tag_form(Tag.관형격조사, "의").context()
    .tag_form(Tag.일반명사, "말").if_spaced()
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_제 말 하다_2_띄어쓰기").rank(2)
    .tag_form(Tag.대명사, "저")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.일반명사, "말").if_not_spaced()
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .msg("'제 말 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_남 말 하다_띄어쓰기")
    .tag_form(Tag.일반명사, "남").context()
    .tag_form(Tag.일반명사, "말").context()
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "듯").context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_인가 하다_띄어쓰기")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.연결어미, "ᆫ가")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "고").context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_ㄴ다 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆫ다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_부사_하다_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"살살", "오래"}))
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'{form[0]} 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_보조사_하다_띄어쓰기")
    .tag_form(Tag.보조사, "까지")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    # *rule().id("VV_연결어미_하다_띄어쓰기")
    # .AND(tag(Tag.연결어미), forms({"라고", "다고"})).context()
    # .AND(AND(tags({Tag.동사, Tag.보조용언}), form("하")), longer(1)).if_not_spaced()
    # .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_연결어미_하다_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"ᆯ라고", "ᆯ려고", "ᆯ려", "을까"}))
    .AND(tags({Tag.동사, Tag.보조용언}), form("하"), longer(1)).if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_연결어미_하다_2_하라 하다_띄어쓰기")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.연결어미, "라")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하"), longer(1)).if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_연결어미_하다_3_뭐라 하다_띄어쓰기")
    .tag_form(Tag.대명사, "뭐").context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "라")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하"), longer(1)).if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_일반부사_하다_붙여쓰기")
    .AND(tag(Tag.일반부사), forms(하다_VV_MAG_MUST_ATTACHED))
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'{form[0]}하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_가까이하다_붙여쓰기")
    .tag(Tag.목적격조사).context() # 1년 가까이 해 왔다~ 같은 식에서 오탐
    .tag_form(Tag.일반부사, "가까이")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'가까이하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_하다_특정 연결어미 뒤_띄어쓰기")
    .tag_form(Tag.연결어미, "냐")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_하다_특정 종결어미 뒤_띄어쓰기")
    .tag_form(Tag.종결어미, "냐")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_하다_(5)_띄어쓰기")
    .forms({"툭", "탕", "쾅", "쿵"})
    .tag(Tag.닫는부호).opt()
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'{form[0]} 하다'로 띄어 써야 합니다.").build(),    

    *rule().id("VV_하다_(6)_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.명사파생접미사})
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "면").context()
    .AND(tag(Tag.일반부사), forms({"역시", "가장"})).context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.")
    .detail("'이야기의 화제로 삼다'의 의미인 경우, 띄어 써야 합니다.\n예시: 여행지 하면 역시 제주도지.").build(),

    *rule().id("VV_하다_(6)_2_띄어쓰기").rank(3)
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.명사파생접미사})
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "면").context()
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사}).context()
    .tag(Tag.명사파생접미사).opt().context()
    .tag(Tag.관형격조사).opt().context()
    .tag_form(Tag.일반명사, "전유물").context()
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.")
    .detail("'이야기의 화제로 삼다'의 의미인 경우, 띄어 써야 합니다.\n예시: 여행지 하면 역시 제주도지.").build(),
    
    *rule().id("VV_하다_(6)_3_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "고").context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_하다_(10)_띄어쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.수사).context()
    .forms(MONEY_DETERMINERS)
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_하다_(10)_2_띄어쓰기")
    .tag_form(Tag.선어말어미, "겠").context()
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_하다_띄어쓰기")
    .AND(tag(Tag.일반명사), forms(하다_DENYS))
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'{form[0]} 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_준비 하다_띄어쓰기")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.일반명사, "준비")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .msg("'준비'를 꾸미는 말이 있으므로 '준비 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_이렇다 하다_띄어쓰기")
    .tag_form(Tag.형용사규칙활용, "이렇").context()
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_쯤 해서_띄어쓰기")
    .tag_form(Tag.일반명사, "쯔음")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_~만 해도_띄어쓰기")
    .tag_form(Tag.일반명사, "전").context()
    .tag(Tag.보조사).opt().context()
    .tag_form(Tag.보조사, "만")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "어도")
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_~까 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆯ까")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_~니 ~니 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "니").context()
    .any().context()
    .any().opt().context()
    .tag_form(Tag.연결어미, "니")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_~다 하면_띄어쓰기")
    .tags(TagGroup.용언 | {Tag.선어말어미}).context()
    .tag_form(Tag.연결어미, "다").context()
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "면").context()
    .msg("하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_~는가 하면_띄어쓰기")
    .tag_form(Tag.연결어미, "는가")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_되다_띄어쓰기")
    .tag(Tag.수사).context()
    .tag(Tag.의존명사)
    .tag_form(Tag.동사파생접미사, "되").if_not_spaced()
    .msg("'되다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_않다_띄어쓰기")
    .tags({Tag.일반명사, Tag.일반부사})
    .tag_form(Tag.동사, "않").if_not_spaced()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_OO짓다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"결론", "매듭", "관련", "결정", "눈물", "결말", "종결", "죄", "줄", "짝", "특징", "한숨", "규정"}))
    .tag_form(Tag.동사규칙활용, "짓").if_spaced()
    .msg("'{form[0]}짓다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_OO 짓다_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"미소", "웃음", "표정", "단정", "확정"}))
    .tag_form(Tag.동사규칙활용, "짓").if_not_spaced()
    .msg("'{form[0]} 짓다'로 띄어 써야 합니다.").build(),
 
    *rule().id("VV_다 하다_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"별짓"})).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반부사, "다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'다 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_다하다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"수명", "최선", "전력", "의무"})).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반부사, "다")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'다하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_다하다_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"수명", "최선", "전력", "의무"})).context()
    .tag(Tag.보조사).context()
    .tag(Tag.일반부사).opt().context()
    .tag_form(Tag.일반부사, "다")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'다하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_다 뒤의 용언_띄어쓰기")
    .tag_form(Tag.일반부사, "다")
    .AND(tags(TagGroup.용언), NOT(forms({"하", "잡"}))).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))\'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VV_마음먹다_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.관형격조사})).context()
    .tag_form(Tag.일반명사, "마음")
    .tag_form(Tag.동사, "먹").if_spaced()
    .msg("'마음먹다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_손잡다_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.관형격조사})).context()
    .tag_form(Tag.일반명사, "손")
    .tag_form(Tag.동사불규칙활용, "잡").if_spaced()
    .msg("'손잡다'로 붙여 써야 합니다.").build(),
    ## 그룹 끝

    *rule().id("VV_가져/모셔/데려다_주다/드리다_붙여쓰기")
    .AND(tag(Tag.동사), forms({"가지", "모시", "데리"}))
    .tag_form(Tag.연결어미, "어다")
    .AND(tag(Tag.보조용언), forms({"주", "드리"})).if_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"어다\", \"연결어미\")){form[2]}다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_뭐 하다_띄어쓰기")
    .AND(tag(Tag.대명사), forms({"뭐", "뭣"}))
    .tag_form(Tag.동사, "하").if_not_spaced()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.의존명사, "거").context()
    .msg("'뭐 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_뭐 하다_2_띄어쓰기")
    .tag_form(Tag.연결어미, "더니").context()
    .AND(tag(Tag.대명사), forms({"뭐", "뭣"}))
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'뭐 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_뭐 하다_3_띄어쓰기")
    .AND(NOT(forms({"좀", "참", "참으로"})), NOT(tag_form(Tag.보조사, "ᆫ")), NOT(tag_form(Tag.보조사, "는"))).context()
    .AND(forms({"뭐", "뭣"}))
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'무엇을 하다'의 의미인 경우, '뭐 하다'로 띄어 써야 합니다. '민망하다'의 의미인 경우에는 붙여 씁니다. (예: 빈손으로 오기 뭐해서 가져왔어요.)").build(),

        *rule().id("VV_뭐 하다_3_띄어쓰기_SUP").sup(2)
        .AND(NOT(forms({"좀", "참", "참으로"})), NOT(tag_form(Tag.보조사, "ᆫ")), NOT(tag_form(Tag.보조사, "는"))).context()
        .AND(tag(Tag.대명사), forms({"뭐", "뭣"}))
        .tag_form(Tag.동사, "하").if_not_spaced()
        .tag_form(Tag.관형사형전성어미, "ᆯ").context()
        .tag_form(Tag.일반명사, "정도").context().build(),

    *rule().id("VV_뭐 하다_4_띄어쓰기")
    .AND(tag(Tag.대명사), forms({"뭐", "뭣"}))
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "러").context()
    .msg("'뭐 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_뭐 하다_뭐 하는_띄어쓰기")
    .tag_form(Tag.대명사, "뭐")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'뭐 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_뭐 하다_뭐 하실 거_띄어쓰기")
    .form("뭐")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.선어말어미, "시").context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "거").context()
    .tag(Tag.긍정지정사).opt().context()
    .tag(Tag.종결어미).context()
    .msg("'뭐 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_잘못되다_붙여쓰기")
    .tag_form(Tag.일반부사, "잘못")
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'잘못되다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_뒤로하다_붙여쓰기")
    .NOT(tag_form(Tag.관형사, "그")).context()
    .tag_form(Tag.일반명사, "뒤")
    .tag_form(Tag.부사격조사, "로")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'뒤로하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_어서 오세요_띄어쓰기")
    .tag_form(Tag.일반부사, "어서")
    .tag_form(Tag.동사, "오").if_not_spaced()
    .msg("'어서 오세요'로 띄어 써야 합니다.").build(),

    *rule().id("VV_그만두다_붙여쓰기")
    .tag_form(Tag.일반부사, "그만")
    .tag_form(Tag.동사, "두").if_spaced()
    .msg("'멈추다'의 의미일 경우, '그만두다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_비 오다_띄어쓰기")
    .tag_form(Tag.일반명사, "비")
    .AND(tag_form(Tag.동사, "오"), tag_form(Tag.동사, "내리"))
    .msg("'비 오다', '비 내리다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_주고받다_붙여쓰기")
    .tag_form(Tag.동사, "주")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사불규칙활용, "받").if_spaced()
    .msg("'주고받다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_갖다/바래_다_주다_붙여쓰기")
    .AND(tag(Tag.동사), forms({"갖", "바래"}))
    .tag_form(Tag.연결어미, "다")
    .AND(tag(Tag.보조용언), forms({"주", "드리"})).if_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"다\", \"연결어미\")){form[2]}다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_안절부절못하다_붙여쓰기")
    .tag_form(Tag.일반부사, "안절부절")
    .tag_form(Tag.일반부사, "못").if_spaced()
    .tag_form(Tag.동사, "하")
    .msg("'안절부절못하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_안절부절못하다_2_붙여쓰기")
    .tag_form(Tag.일반부사, "안절부절")
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'안절부절못하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_차고 넘치다_띄어쓰기")
    .tag_form(Tag.동사, "차")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "넘치").if_not_spaced()
    .msg("'차고 넘치다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_띄어쓰기")
    .tag_form(Tag.보조사, "만").context()
    .tag_form(Tag.보조사, "은").context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_안 되다_2_띄어쓰기")
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_3_띄어쓰기")
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .tag_form(Tag.선어말어미, "었었").context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_4_띄어쓰기")
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"므로", "고", "려고", "ᆫ다며", "ᆫ다고", "ᆫ다는", "는데", "는", "냐고", "다", "며", "ᆯ려면"})).context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),
    
        *rule().id("VV_안 되다_4_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.일반부사, "잘").context()
        .tag_form(Tag.일반부사, "안")
        .tag_form(Tag.동사, "되").if_not_spaced().context()
        .AND(tag(Tag.연결어미), forms({"므로", "고", "려고", "ᆫ다며", "ᆫ다고", "ᆫ다는", "는데", "는", "냐고", "다", "며", "ᆯ려면"})).context().build(),
        
    *rule().id("VV_안 되다_5_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.명사파생접미사).context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_6_띄어쓰기")
    .tag_form(Tag.일반명사, "얼마").context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .NOT(forms({"ᆫ다고", "ᆫ다는", "는데", "는"})).context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_안 되다_안 될 때_띄어쓰기")
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .form("때").context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_~선 안 됐다_띄어쓰기")
    .tag_form(Tag.연결어미, "어서").context()
    .tag_form(Tag.보조사, "ᆫ").context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_안 된 결과_띄어쓰기")
    .tag(Tag.주격조사).context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.일반명사, "결과").context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_연결어미_띄어쓰기")
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"ᆫ다고", "ᆫ다는", "는데", "니", "다가", "니까", "지만"})).context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

        *rule().id("VV_안 되다_연결어미_띄어쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.일반부사, "잘").context()
        .tag_form(Tag.일반부사, "잘").opt().context()
        .tag_form(Tag.일반부사, "안").context()
        .tag_form(Tag.동사, "되").if_not_spaced()
        .AND(tag(Tag.연결어미), forms({"ᆫ다고", "ᆫ다는", "는데", "니", "다가"})).context()
        .build(),

    *rule().id("VV_안 되다_종결어미_띄어쓰기")
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .NOT(tag_form(Tag.일반부사, "잘")).opt().context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .tag(Tag.종결어미).context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_안 돼_쉼표_띄어쓰기")
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .NOT(tag_form(Tag.일반부사, "잘")).opt().context()
    .tag_form(Tag.일반부사, "안").context()
    .tag_form(Tag.동사, "되").if_not_spaced()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.구분부호, ",").context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안 되다_관형사형전성어미_띄어쓰기")
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .NOT(tag_form(Tag.일반부사, "잘")).context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .AND(tag(Tag.관형사형전성어미), forms({"는", "냐는", "ᆯ", "ᆫ다는"})).context()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_말이 안 되다_띄어쓰기")
    .tag_form(Tag.일반명사, "말").context()
    .tags(TagGroup.조사).opt().context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'안 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_안되다_정 안되면_붙여쓰기")
    .form("정").context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.주격조사).opt().context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'안되다'로 붙여 써야 합니다.")
    .detail("'정 안되면'과 같은 문장에서는 '부족하다'의 의미이므로, 한 단어인 '안되다'의 쓰임입니다. 따라서 '안되다'를 붙여 써야 합니다.").build(),

    *rule().id("VV_잘되다_붙여쓰기")
    .tag_form(Tag.일반부사, "더").context()
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'잘되다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_잘되다_2_붙여쓰기")
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "되").if_spaced()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "있").context()
    .msg("'잘되다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_잘되다_3_붙여쓰기")
    .AND(tag(Tag.일반부사), forms({"다", "참", "전부", "마침"})).context()
    .tag_form(Tag.일반부사, "잘")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되")).if_spaced()
    .msg("'잘되다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_잘되다_4_붙여쓰기")
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "되")
    .tag_form(Tag.명사형전성어미, "기").context()
    .tag_form(Tag.목적격조사, "를").context()
    .tag_form(Tag.동사, "바라").context()
    .msg("'잘되다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_일반명사_해_보이다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.형용사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "보이").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미")) 보이다\'로 띄어 써야 합니다.').build(),

    *rule().id("VV_용언_보이다_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "보이").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미")) 보이다\'로 띄어 써야 합니다.').build(),

    *rule().id("VV_기어올라 오다_띄어쓰기")
    .tag_form(Tag.동사, "기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "올라오").if_spaced()
    .msg("'기어올라 오다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_~다 치다_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "다").context()
    .tag_form(Tag.동사, "치").if_not_spaced()
    .msg("'치다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_뒤따라오다_붙여쓰기")
    .tag_form(Tag.동사, "뒤따르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오").if_spaced()
    .msg("'뒤따라오다'는 한 단어이므로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_명사_말다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사, "말").if_not_spaced()
    .msg("'말다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_가득 차다_띄어쓰기")
    .tag_form(Tag.일반부사, "가득")
    .tag_form(Tag.동사, "차").if_not_spaced()
    .msg("'가득 차다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_본척만척하다_붙여쓰기")
    .tag_form(Tag.일반부사, "본척만척")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'본척만척하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_본체만체하다_붙여쓰기")
    .tag_form(Tag.일반부사, "본체만체")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'본체만체하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_잘 못하다_붙여쓰기")
    .tag_form(Tag.일반부사, "잘")
    .any().opt()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'잘 못하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_~까 말까 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆯ까")
    .tag_form(Tag.동사, "말").if_not_spaced()
    .tag_form(Tag.연결어미, "ᆯ까")
    .msg("'~까 말까'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_~나 마나_띄어쓰기")
    .tag_form(Tag.연결어미, "나")
    .tag_form(Tag.동사, "말").if_not_spaced()
    .tag_form(Tag.연결어미, "나")
    .msg("'~나 마나'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_~든 말든_띄어쓰기")
    .tag_form(Tag.연결어미, "든")
    .tag_form(Tag.동사, "말").if_not_spaced()
    .tag_form(Tag.연결어미, "든")
    .msg("'~든 말든'으로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_제대로 되다_띄어쓰기")
    .tag_form(Tag.일반부사, "제대로")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'되다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_대명사_오다_띄어쓰기")
    .tag(Tag.대명사)
    .tag_form(Tag.동사, "오").if_not_spaced()
    .msg("'오다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_참다못하다_붙여쓰기")
    .tag_form(Tag.동사, "참")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.일반부사, "못").if_spaced()
    .tag_form(Tag.동사파생접미사, "하")
    .msg("'참다못하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_참다못하다_2_붙여쓰기")
    .tag_form(Tag.동사, "참")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.보조용언, "못하").if_spaced()
    .msg("'참다못하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_듣다못하다_붙여쓰기")
    .tag_form(Tag.동사, "듣")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.일반부사, "못").if_spaced()
    .tag_form(Tag.동사파생접미사, "하")
    .msg("'듣다못하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_마주하다_붙여쓰기")
    .tag_form(Tag.일반부사, "마주")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'마주하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_버릇되다_붙여쓰기")
    .tag_form(Tag.일반명사, "버릇")
    .tag_form(Tag.동사파생접미사, "되").if_spaced()
    .msg("'버릇되다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_밤새다_붙여쓰기")
    .tag_form(Tag.일반명사, "밤")
    .tag_form(Tag.동사, "새우").if_spaced()
    .any()
    .msg("'merge((\"밤새우\", \"동사\"), ({dform[2]}, {dtag[2]}))'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("VV_오래가다_붙여쓰기")
    .tag_form(Tag.일반부사, "오래")
    .tag_form(Tag.동사, "가").if_spaced()
    .msg("'오래가다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_눌러앉다_붙여쓰기")
    .NOT(tag(Tag.목적격조사)).context()
    .tag_form(Tag.동사, "누르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "앉").if_spaced()
    .msg("'자리를 차지하다'의 의미인 경우 '눌러앉다'로 붙여 써야 합니다. '눌러서 앉다'인 경우는 띄어 써 주세요.").build(),
        
    *rule().id("VV_저버리다_붙여쓰기")
    .AND(tags({Tag.감탄사, Tag.관형사}), form("저"))
    .tag_form(Tag.동사, "버리").if_spaced()
    .msg("'저버리다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_가만있다_붙여쓰기")
    .tag_form(Tag.일반부사, "가만")
    .tag_form(Tag.동사, "있").if_spaced()
    .msg("'가만있다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_큰코다치다_붙여쓰기")
    .tag_form(Tag.형용사, "크")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "코")
    .tag_form(Tag.동사, "다치").if_spaced()
    .msg("'큰코다치다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_몸조심하다_붙여쓰기")
    .tag_form(Tag.일반명사, "몸")
    .tag_form(Tag.일반명사, "조심")
    .tag_form(Tag.동사파생접미사, "하")
    .msg("'몸조심하다'로 붙여 써야 합니다.").build(),
        
    *rule().id("VV_울고불고하다_붙여쓰기")
    .tag_form(Tag.동사, "울")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "불")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "하")
    .msg("'울고불고하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_한바탕하다_붙여쓰기")
    .tag_form(Tag.일반부사, "한바탕")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'한바탕하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_가로막다_붙여쓰기")
    .tag_form(Tag.일반부사, "가로")
    .AND(tag(Tag.동사), forms({"막히", "막"})).if_spaced()
    .msg("'가로{form[1]}다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_셈 치다_띄어쓰기")
    .tag_form(Tag.의존명사, "셈")
    .tag_form(Tag.동사, "치").if_not_spaced()
    .msg("'셈 치다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_마주 보다_띄어쓰기")
    .tag_form(Tag.일반부사, "마주")
    .tag_form(Tag.동사, "보").if_not_spaced()
    .msg("'마주 보다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_둘째 치다_띄어쓰기")
    .tag_form(Tag.수사, "둘째")
    .tag_form(Tag.동사, "치").if_not_spaced()
    .msg("'둘째 치다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_못다 하다_띄어쓰기")
    .tag_form(Tag.일반부사, "못다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'못다 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_이쯤 하다_띄어쓰기")
    .tag_form(Tag.일반부사, "이쯤")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'이쯤 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_그쯤하다_붙여쓰기")
    .AND(tags({Tag.대명사, Tag.관형사}), form("그"))
    .tag_form(Tag.명사파생접미사, "쯤")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'그쯤하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_헤어나오다_띄어쓰기")
    .tag_form(Tag.동사, "헤어나오")
    .msg("'헤어 나오다'로 띄어 쓰거나, '헤어나다'로 써야 합니다.").build(),

    *rule().id("VV_나 몰라라_띄어쓰기")
    .tag_form(Tag.대명사, "나")
    .tag_form(Tag.동사, "모르").if_not_spaced()
    .tag_form(Tag.연결어미, "어라")
    .msg("'나 몰라라'로 띄어 써야 합니다.").build(),

    *rule().id("VV_가져다 달다_띄어쓰기")
    .tag_form(Tag.동사, "가지")
    .tag_form(Tag.연결어미, "어다")
    .tag_form(Tag.보조용언, "달").if_not_spaced()
    .any()
    .msg("'가져다 merge((\"달\", \"보조용언\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),   

    *rule().id("VV_데려다 달다_띄어쓰기")
    .tag_form(Tag.동사, "데리")
    .tag_form(Tag.연결어미, "어다")
    .tag_form(Tag.보조용언, "달").if_not_spaced()
    .any()
    .msg("'데려다 merge((\"달\", \"보조용언\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("VV_헛되이 하다_띄어쓰기")
    .tag_form(Tag.일반부사, "헛되이")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'헛되이 하다'로 띄어 써야 합니다.").build(),
    
    # merge 결과가 이상해서 분리
    *rule().id("VV_베어 넘기다_띄어쓰기")
    .tag_form(Tag.동사, "베")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "넘기").if_not_spaced()
    .msg("'베어 넘기다'로 띄어 써야 합니다.").build(),

    # merge 결과가 이상해서 분리
    *rule().id("VV_기어다니다_붙여쓰기")
    .tag_form(Tag.동사, "기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "다니").if_spaced()
    .msg("'기어다니다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_이래라저래라 하다_띄어쓰기")
    .tag_form(Tag.일반부사, "이래라저래라")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'이래라저래라 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_적당히 하다_띄어쓰기")
    .tag_form(Tag.일반부사, "적당히")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'적당히 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_계속하다_붙여쓰기")
    .tag_form(Tag.일반부사, "계속")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'계속하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_계속하다_2_붙여쓰기")
    .tag_form(Tag.일반명사, "계속")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .tag_form(Tag.연결어미, "어야").context()
    .msg("'계속하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_계속하다_3_붙여쓰기")
    .tag_form(Tag.일반명사, "계속")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'계속하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_계속하다_4_붙여쓰기")
    .tag_form(Tag.일반부사, "계속")
    .tag_form(Tag.동사, "해보").if_spaced()
    .msg("'계속해 보다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_OO부리다_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사, "부리").if_not_spaced()
    .msg("'{dform[0]} 부리다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_사그라들다_붙여쓰기")
    .tag_form(Tag.동사, "사")
    .tag_form(Tag.종결어미, "그라")
    .tag_form(Tag.동사, "들").if_spaced()
    .msg("'사그라들다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_우러나오다_붙여쓰기")
    .tag_form(Tag.어근, "우러")
    .tag_form(Tag.동사, "나오").if_spaced()
    .msg("'우러나오다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_나타내다_붙여쓰기")
    .tag_form(Tag.어근, "나타")
    .tag_form(Tag.동사, "내").if_spaced()
    .msg("'나타내다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_그만하다_붙여쓰기")
    .tag_form(Tag.일반부사, "그만")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'그만하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_똑 부러지다_띄어쓰기")
    .tag_form(Tag.일반부사, "똑")
    .tag_form(Tag.동사, "부러지").if_not_spaced()
    .msg("'똑 부러지다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_위해_띄어쓰기")
    .tags(TagGroup.전부 - {Tag.여는부호})
    .tag_form(Tag.동사, "위하").if_not_spaced()
    .msg("'위하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_쩔쩔매다_붙여쓰기")
    .form("쩔쩔")
    .tag_form(Tag.동사, "매").if_spaced()
    .msg("'쩔쩔매다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_들고나오다_붙여쓰기")
    .NOT(form("손")).context()
    .tag_form(Tag.동사, "들")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "나오").if_spaced()
    .msg("'들고나오다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_쳐주다_붙여쓰기")
    .AND(tag(Tag.형용사), forms({"비싸", "높"})).context()
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_spaced()
    .msg("'쳐주다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_쳐주다_2_붙여쓰기")
    .tag_form(Tag.일반명사, "값").context()
    .any().context()
    .any().context()
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_spaced()
    .msg("'쳐주다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_쯤 하다_띄어쓰기")
    .tag_form(Tag.명사파생접미사, "쯤").context()
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .msg("'쯤 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_함께하다_붙여쓰기")
    .AND(tag(Tag.부사격조사), forms({"와", "과", "에"})).context()
    .tag(Tag.보조사).opt().context()
    .tag_form(Tag.일반부사, "함께")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'함께하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_함께하다_2_붙여쓰기")
    .tag_form(Tag.일반명사, "동안").context()
    .tag_form(Tag.일반부사, "함께")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'함께하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_함께하다_3_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"운명", "행동"})).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반부사, "함께")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'함께하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_함께하다_4_붙여쓰기")
    .tag_form(Tag.일반부사, "함께")
    .tag_form(Tag.동사, "하").if_spaced()
    .AND(tag(Tag.관형사형전성어미), forms({"는", "ᆫ"}))
    .tag_form(Tag.일반명사, "동안").context()
    .msg("'함께하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_놀러 오다_띄어쓰기")
    .tag_form(Tag.동사, "놀러오")
    .msg("'놀러 오다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_이름하다_붙여쓰기")
    .tag_form(Tag.일반명사, "이름")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .tag_form(Tag.연결어미, "어")
    .msg("'이름하여'로 붙여 써야 합니다.").build(),

    *rule().id("VV_게_되다_띄어쓰기")
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'~게 되다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_잘하다_붙여쓰기")
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "하").if_spaced()
    .tag_form(Tag.선어말어미, "시").context()
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.종결어미, "습니다").context()
    .msg("'잘하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_잘하다_2_붙여쓰기")
    .tag_form(Tag.일반부사, "아무리").context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.목적격조사).opt().context()
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'잘하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_잘하다_3_붙여쓰기")
    .tag_form(Tag.대명사, "뭐").context()
    .tag_form(Tag.수사, "하나").context()
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'잘하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_지 못하다 이외_못 하다_띄어쓰기")
    .NOT(form("잘")).context()
    .AND(
        NOT(AND(tag(Tag.연결어미), forms({"지", "ᆯ지"}))),
        NOT(tag(Tag.일반부사)),
    ).context()
    .AND(
        NOT(AND(tag(Tag.연결어미), forms({"지", "도", "니", "ᆯ지"}))),
        NOT(tag_form(Tag.목적격조사, "ᆯ")),
        NOT(tags({Tag.일반부사, Tag.일반명사})),
        NOT(AND(tag(Tag.보조사), forms({"ᆫ", "도", "은"}))),
    ).context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .NOT(tag_form(Tag.연결어미, "어도")).context()
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때, 또는 '적어도'의 의미일 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.\n또한 '못해도 80점은 맞겠다'와 같은 경우에도 붙여 씁니다.")
    .build(),

        *rule().id("VV_지 못하다 이외_못 하다_띄어쓰기_SUP").sup(2)
        .AND(tag(Tag.일반명사), forms({"공부", "체육", "수학"})).context()
        .tags({Tag.목적격조사, Tag.보조사}).context()
        .tag_form(Tag.일반부사, "못")
        .tag_form(Tag.동사, "하").if_not_spaced().build(),
        
        *rule().id("VV_지 못하다 이외_못 하다_띄어쓰기_SUP_2").sup(2)
        .tag_form(Tag.부사격조사, "보다").context()
        .tag_form(Tag.일반부사, "못")
        .tag_form(Tag.동사, "하").if_not_spaced().build(),

    *rule().id("VV_명사_못 하다_띄어쓰기")
    .NOT(form("잘")).context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.일반부사, "못").if_spaced()
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .NOT(tag_form(Tag.연결어미, "어도")).context() # 못해도
    .NOT(form("먹")).context() # 못 해 먹겠다 떄문에
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.").build(),

    *rule().id("VV_명사_못 하다_2_띄어쓰기")
    .NOT(form("잘")).context()
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "못").if_not_spaced()
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'{dform[0]} 못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.").build(),
    
    *rule().id("VV_못 하다_못 한 채_띄어쓰기")
    .tag_form(Tag.일반부사, "못").if_spaced()
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "채").context()
    .msg("'못 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_아무_못 하다_띄어쓰기")
    .AND(tags({Tag.일반부사, Tag.관형사}), form("아무")).context()
    .any().context()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.").build(),
    
    *rule().id("VV_아무것_못 하다_띄어쓰기")
    .tag_form(Tag.일반명사, "아무것").context()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_not_spaced()
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.").build(),

    *rule().id("VV_일반부사_못 하다_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"전혀"})).context()
    .tag_form(Tag.일반부사, "못").if_spaced()
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.")
    .build(),

    *rule().id("VV_못 하다_못 하게 만들다_띄어쓰기")
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_not_spaced()
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.동사, "만들").context()
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.").build(),

    *rule().id("VV_못 하다_못 할 정도_띄어쓰기")
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.일반명사, "정도").context()
    .msg("'못 하다'로 띄어 써야 합니다.")
    .detail("'못 하다'로 띄어 쓰는 경우는 행위가 불가능함을 나타낼 때 띄어 써야 합니다. '못하다'로 붙여 쓰는 경우는 가능하지만 잘하지는 못할 때 붙여 써야 합니다.\n\n예를 들어, '수영을 못 하다'는 수영을 아예 할 수 없는 경우를 지칭합니다. '수영을 못하다'는 할 수는 있으나 실력이 뛰어나지는 않을 때를 지칭합니다.").build(),

    *rule().id("VV_못 하다_못 하도록_띄어쓰기")
    .NOT(AND(tag(Tag.연결어미), forms({"지", "ᆯ지"}))).context()
    .AND(
        NOT(AND(tag(Tag.연결어미), forms({"지", "도", "니", "ᆯ지"}))),
        NOT(tag_form(Tag.목적격조사, "ᆯ")),
        NOT(AND(tag(Tag.보조사), forms({"ᆫ", "도", "은"}))),
    ).context()
    .tag_form(Tag.보조용언, "못하")
    .tag_form(Tag.연결어미, "도록")
    .msg("'못 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_못 하다_결국 못 했다_띄어쓰기")
    .tag_form(Tag.일반부사, "결국").context()
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .tag_form(Tag.선어말어미, "었").context()
    .msg("'못 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_못 하다_에서는/에선_띄어쓰기")
    .tag_form(Tag.부사격조사, "에서").context()
    .tag_form(Tag.보조사, "ᆫ").context().opt()
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced()
    .msg("'못 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_못_동사_띄어쓰기")
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용}), NOT(forms({"하", "되", "쓰", "사", "살"}))).if_not_spaced()
    .msg("'못 merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_못_쓰다_띄어쓰기")
    .tag_form(Tag.일반명사, "사족").context()
    .tag_form(Tag.목적격조사, "을").context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "쓰").if_not_spaced()
    .msg("'못 쓰다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_못 살다_띄어쓰기")
    .tag_form(Tag.일반명사, "얼마").context()
    .tag_form(Tag.동사, "못살")
    .msg("'못 살다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_듯하다_붙여쓰기")
    .tag_form(Tag.의존명사, "듯")
    .AND(tags({Tag.동사, Tag.형용사파생접미사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'듯하다'로 붙여 써야 합니다.").build(),

        *rule().id("VV_듯하다_붙여쓰기_SUP").sup(2)
        .tag_form(Tag.동사, "알").context()
        .tag_form(Tag.관형사형전성어미, "ᆯ").context()
        .tag_form(Tag.의존명사, "듯").context()
        .tag_form(Tag.동사, "말").context()
        .tag_form(Tag.관형사형전성어미, "ᆯ").context()
        .tag_form(Tag.의존명사, "듯")
        .tag_form(Tag.보조용언, "하").if_spaced().build(),
    
    *rule().id("VV_~해 보이다_띄어쓰기")
    .tag(Tag.어근).context()
    .tag(Tag.형용사파생접미사).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.동사, "보이").if_not_spaced()
    .msg("'보이다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VV_맞아떨어지다_붙여쓰기")
    .tag(Tag.일반부사).context()
    .tag_form(Tag.동사, "맞")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "떨어지").if_spaced()
    .msg("'어떤 기준에 맞다' 또는 '잘 어울리다'의 의미인 경우, '맞아떨어지다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_주춤하다_붙여쓰기")
    .tag_form(Tag.일반부사, "주춤")
    .tag_form(Tag.동사파생접미사, "하").if_spaced()
    .msg("'주춤하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_맞이하다_붙여쓰기")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.어근, "맞이")
    .tag_form(Tag.동사파생접미사, "하").if_spaced()
    .msg("'맞이하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_알다_띄어쓰기") # 토크나이저가 잘못 분해해서 분리
    .tag_form(Tag.의존명사, "줄").context()
    .tag_form(Tag.일반명사, "아").if_not_spaced()
    .tag_form(Tag.보조사, "는").context()
    .msg("'알다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_자리 잡다_띄어쓰기")
    .tag_form(Tag.동사불규칙활용, "자리잡")
    .msg("'자리 잡다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_어찌하다_붙여쓰기")
    .tag_form(Tag.일반부사, "어찌")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'어찌하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_먹어 치우다_띄어쓰기")
    .tag_form(Tag.동사, "먹어치우")
    .msg("'먹어 치우다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_먹고살다_붙여쓰기")
    .NOT(tag(Tag.목적격조사)).context()
    .tag_form(Tag.동사, "먹")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "살").if_spaced()
    .msg("'생계를 유지하다'의 의미일 경우, '먹고살다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_내놓다_붙여쓰기")
    .NOT(tag(Tag.일반명사)).context()
    .tag_form(Tag.동사, "내")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "놓").if_spaced()
    .msg("'내놓다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_~어들어 오다_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "들어오").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미"))들어 오다\'로 띄어 써야 합니다.').build(),
    
    *rule().id("VV_~어들어 가다_띄어쓰기").rank(4)
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "들어가").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미"))들어 가다\'로 띄어 써야 합니다.').build(),
    
        *rule().id("VV_따라 들어가다_띄어쓰기")
        .tag_form(Tag.동사, "따르")
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.동사, "들어가").if_not_spaced()
        .msg("'따라 들어가다'로 띄어 써야 합니다.").build(),
        
        *rule().id("VV_잡혀 들어가다_띄어쓰기")
        .tag_form(Tag.동사, "잡히")
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.동사, "들어가").if_not_spaced()
        .msg("'잡혀 들어가다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_엎치락뒤치락하다_붙여쓰기")
    .tag_form(Tag.일반부사, "엎치락")
    .tag_form(Tag.동사, "뒤치")
    .tag_form(Tag.연결어미, "락")
    .AND(tags({Tag.동사, Tag.보조용언}), forms("하")).if_spaced()
    .msg("'엎치락뒤치락하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_O어_주러 오다_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag(Tag.연결어미).context()
    .tag_form(Tag.보조용언, "주").context()
    .tag_form(Tag.연결어미, "러")
    .tag_form(Tag.동사, "오").if_not_spaced()
    .msg("'오다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VV_몰아치다_띄어쓰기")
    .tags(TagGroup.조사 - {Tag.목적격조사}).context()
    .tag_form(Tag.동사, "몰")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "치").if_spaced()
    .msg("'몰아치다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_큰소리치다_붙여쓰기").rank(2)
    .tag_form(Tag.형용사, "크")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "소리")
    .tag_form(Tag.동사, "치").if_spaced()
    .msg("'큰소리치다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_큰소리치다_2_붙여쓰기")
    .tag_form(Tag.형용사, "크")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "소리").if_spaced()
    .tag_form(Tag.동사, "치")
    .msg("'큰소리치다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_다잡다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"마음", "정신"})).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반부사, "다")
    .tag_form(Tag.동사불규칙활용, "잡").if_spaced()
    .msg("'다잡다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_물리치다_붙여쓰기")
    .tag_form(Tag.일반명사, "물리")
    .tag_form(Tag.동사, "치").if_spaced()
    .tags({Tag.관형사형전성어미, Tag.연결어미}).context()
    .msg("'물리치다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_빨려 들어가다_띄어쓰기")
    .tag_form(Tag.동사, "빨려들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "가").if_not_spaced()
    .msg("'빨려 들어가다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_한잔하다_붙여쓰기")
    .NOT(tags({Tag.일반명사, Tag.고유명사, Tag.명사파생접미사})).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "잔")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'한잔하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_욱여넣다_붙여쓰기")
    .tag_form(Tag.일반부사, "욱")
    .tag_form(Tag.동사, "이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "넣")
    .msg("'욱여넣다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_욱여넣다_2_붙여쓰기")
    .tag_form(Tag.일반명사, "욱여")
    .tag_form(Tag.동사, "넣").if_spaced()
    .msg("'욱여넣다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_못 되다_띄어쓰기")
    .tag(Tag.관형사형전성어미).context()
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("편")).context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "되").if_not_spaced()
    .msg("'못 되다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VV_한눈팔다_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "눈").if_spaced()
    .tag_form(Tag.동사, "팔").if_spaced()
    .msg("'한눈팔다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_한눈팔다_2_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "눈").if_spaced()
    .tag_form(Tag.동사, "파").if_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'한눈팔다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_구부러지다_붙여쓰기")
    .tag_form(Tag.수사, "구")
    .tag_form(Tag.일반부사, "부러").if_not_spaced()
    .tag_form(Tag.동사, "지")
    .msg("'구부러지다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_구워삶다_붙여쓰기")
    .tag_form(Tag.보조사, "대로").context()
    .tag_form(Tag.동사규칙활용, "굽")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "삶").if_spaced()
    .msg("'생각대로 움직이게 만들다'의 의미인 경우, '구워삶다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_멍때리다_붙여쓰기")
    .tag_form(Tag.일반명사, "멍")
    .tag_form(Tag.동사, "때리").if_spaced()
    .msg("'멍하니 있다'의 의미인 경우, '멍때리다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_R_버림받다_붙여쓰기")
    .tag_form(Tag.동사, "버리")
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .tag_form(Tag.동사불규칙활용, "받").if_spaced()
    .msg("'버림받다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_R_바로잡다_붙여쓰기")
    .tag_form(Tag.일반명사, "실수").context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.일반부사, "바로")
    .tag_form(Tag.동사불규칙활용, "잡").if_spaced()
    .msg("'바로잡다'로 붙여 써야 합니다.").build(),
   
    *rule().id("VV_이루어지다_붙여쓰기").rank(2)
    .tag_form(Tag.동사, "이루")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지").if_spaced()
    .msg("'이루어지다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_밤새다_밤새도록_붙여쓰기")
    .tag_form(Tag.일반명사, "밤")
    .tag_form(Tag.동사, "새").if_spaced()
    .tag_form(Tag.연결어미, "도록")
    .msg("'밤새도록'으로 붙여 써야 합니다.").build(),

    *rule().id("VV_~직하다_붙여쓰기")
    .AND(tag(Tag.동사), forms({"먹", "꺼리"}))
    .AND(tag(Tag.명사형전성어미), forms({"ᆷ", "음"}))
    .tag_form(Tag.보조용언, "직하").if_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({form[1]}, "명사형전성어미"))직하다\'로 붙여 써야 합니다.').build(),

    *rule().id("VV_~직하다_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"바람", "께름", "믿음"}))
    .tag_form(Tag.보조용언, "직하").if_spaced()
    .msg('\'{form[0]}직하다\'로 붙여 써야 합니다.').build(),

    *rule().id("VV_따오다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(따오다_TARGETS)).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "따")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오").if_spaced()
    .msg("'따오다'로 붙여 써야 합니다.")
    .detail("'남의 말이나 글 가운데서 필요한 부분을 끌어오다'의 의미인 '따오다'는 한 단어이므로 붙여 써야 합니다.").build(),

    *rule().id("VV_따오다_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(따오다_TARGETS)).context()
    .tag(Tag.보조사).context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.관형격조사).opt().context()
    .tag(Tag.여는부호).opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag(Tag.닫는부호).opt().context()
    .tag_form(Tag.부사격조사, "에서").context()
    .tag_form(Tag.동사, "따")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오").if_spaced()
    .msg("'따오다'로 붙여 써야 합니다.")
    .detail("'남의 말이나 글 가운데서 필요한 부분을 끌어오다'의 의미인 '따오다'는 한 단어이므로 붙여 써야 합니다.").build(),

    *rule().id("VV_따오다_3_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(따오다_TARGETS)).context()
    .tag(Tag.닫는부호).opt().context()
    .tag_form(Tag.부사격조사, "에서").context()
    .tag_form(Tag.동사, "따")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오").if_spaced()
    .msg("'따오다'로 붙여 써야 합니다.")
    .detail("'남의 말이나 글 가운데서 필요한 부분을 끌어오다'의 의미인 '따오다'는 한 단어이므로 붙여 써야 합니다.").build(),

    *rule().id("VV_잘나가다_붙여쓰기")
    .tag_form(Tag.일반부사, "한창").context()
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "나가").if_spaced()
    .msg("'사회적으로 성공하다'의 의미인 경우, '잘나가다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_울부짖다_붙여쓰기")
    .tag_form(Tag.일반명사, "울부")
    .tag_form(Tag.동사, "짖").if_spaced()
    .msg("'울부짖다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_들어맞다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"해석", "앞뒤"})).context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.동사, "들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "맞").if_spaced()
    .msg("'들어맞다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_멀리하다_붙여쓰기")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반부사, "멀리")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'멀리하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_딴생각하다_붙여쓰기")
    .tag_form(Tag.관형사, "딴")
    .tag_form(Tag.일반명사, "생각").if_spaced()
    .tag_form(Tag.동사, "하")
    .msg("'딴생각하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_딴생각하다_2_붙여쓰기")
    .tag_form(Tag.관형사, "딴")
    .tag_form(Tag.일반명사, "생각").if_not_spaced()
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'딴생각하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_한마디하다_띄어쓰기")
    .tag_form(Tag.일반명사, "한마디")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'한마디하다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_박살나다_띄어쓰기")
    .tag_form(Tag.동사, "박살나")
    .msg("'박살 나다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_혼쭐내다_띄어쓰기")
    .tag_form(Tag.일반명사, "혼쭐")
    .tag_form(Tag.동사, "내주").if_spaced()
    .msg("'혼쭐내 주다'로 띄어 써야 합니다.").build(),

    *rule().id("VV_땡잡다_붙여쓰기")
    .tag_form(Tag.일반부사, "땡")
    .tag_form(Tag.동사불규칙활용, "잡").if_spaced()
    .msg("'행운을 얻다'의 의미인 경우, '땡잡다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_둘째가다_붙여쓰기")
    .tag_form(Tag.수사, "둘째")
    .tag_form(Tag.동사, "가").if_spaced()
    .tag_form(Tag.연결어미, "라면").context()
    .tag_form(Tag.형용사규칙활용, "서럽").context()
    .msg("'둘째가다'로 붙여 써야 합니다.").build(),

    *rule().id("VV_한몫하다_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "몫")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'한몫하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VV_큰일 나다_띄어쓰기")
    .tag_form(Tag.일반명사, "큰일")
    .AND(tags({Tag.대명사, Tag.보조사}), form("나")).if_not_spaced()
    .msg("'큰일 나다'로 띄어 써야 합니다.").build(),
]

_MAG_VV = [
    *rule().id("MAGVV_더_동사_띄어쓰기")
    .tag_form(Tag.일반부사, "더")
    .AND(tags(TagGroup.용언), NOT(form("하"))).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("MAGVV_가로지르다_붙여쓰기")
    .tag_form(Tag.일반부사, "가로")
    .tag_form(Tag.동사, "지르").if_spaced()
    .msg("'가로지르다'로 붙여 써야 합니다..").build(),
]

_NNG_VV = [
    # 붙여 써야 하는 것
    *NNG_and_some("맛", "보", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("손", "쓰", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("기", "죽", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("겁", "먹", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("화", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("힘", "쓰", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("수", "놓", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("수", "놓이", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("한눈", "팔", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("소리", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("눈치", "채", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("남", "모르", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("한잔", "하", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("내기", "하", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("큰소리", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("혼쭐", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("내동댕이", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("결판", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("생색", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("성질", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("혼쭐", "나", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("한턱", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("소문", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("소문", "나", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("작살", "나", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("작살", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("끝장", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("조각", "내", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("조각", "나", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("기승", "부리", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("꺼드럭", "대", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("꺼드럭", "대", "보조용언", SpacingRule.ATTACHED),
    *NNG_and_some("꺼드럭", "거리", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("본", "받", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("주저", "앉", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("앞장", "서", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("욕심", "부리", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("기억", "나", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("물", "오르", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("부릅", "뜨", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("벙", "찌", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("멋", "모르", "동사", SpacingRule.ATTACHED, "'잘 알지 못하다'의 의미인 경우, '멋모르다'로 붙여 써야 합니다."),
    *NNG_and_some("몸", "담", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("틈", "타", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("관", "두", "동사", SpacingRule.ATTACHED, "'그만두다'의 의미인 경우, '관두다'로 붙여 써야 합니다."),
    *NNG_and_some("손", "꼽히", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("땡땡이", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("목", "매달", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("낙인", "찍", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("낙인", "찍히", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("고생", "시키", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("곤두박질", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("덧", "그리", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("덧", "붙", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("덧", "붙이", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("미움", "받", "동사불규칙활용", SpacingRule.ATTACHED),
    *NNG_and_some("발", "맞추", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("뒷걸음", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("두드러", "지", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("맞장구", "치", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("불", "붙", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("우려", "먹", "동사", SpacingRule.ATTACHED),
    *NNG_and_some("불", "내", "동사", SpacingRule.ATTACHED),

    # 띄어 써야 하는 것
    *NNG_and_some("물", "흐르", "동사", SpacingRule.SPACED),
    *NNG_and_some("눈독", "들이", "동사", SpacingRule.SPACED),
    *NNG_and_some("큰일", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("보초", "서", "동사", SpacingRule.SPACED),
    *NNG_and_some("활개", "치", "동사", SpacingRule.SPACED),
    *NNG_and_some("눈물", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("걸음", "하", "동사", SpacingRule.SPACED),
    *NNG_and_some("나이", "들", "동사", SpacingRule.SPACED),
    *NNG_and_some("숨", "쉬", "동사", SpacingRule.SPACED),
    *NNG_and_some("숨", "막히", "동사", SpacingRule.SPACED),
    *NNG_and_some("밥", "먹", "동사", SpacingRule.SPACED),
    *NNG_and_some("초", "치", "동사", SpacingRule.SPACED),
    *NNG_and_some("짜증", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("트집", "잡히", "동사", SpacingRule.SPACED),
    *NNG_and_some("트집", "잡", "동사불규칙활용", SpacingRule.SPACED),
    *NNG_and_some("멋", "부리", "동사", SpacingRule.SPACED),
    *NNG_and_some("박살", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("박살", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("사고", "치", "동사", SpacingRule.SPACED),
    *NNG_and_some("고장", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("신경", "쓰", "동사", SpacingRule.SPACED),
    *NNG_and_some("자리", "잡", "동사불규칙활용", SpacingRule.SPACED),
    *NNG_and_some("짐작", "가", "동사", SpacingRule.SPACED),
    *NNG_and_some("수다", "떨", "동사", SpacingRule.SPACED),
    *NNG_and_some("입", "다물", "동사", SpacingRule.SPACED),
    *NNG_and_some("흉내", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("전세", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("시비", "걸", "동사", SpacingRule.SPACED),
    *NNG_and_some("상처", "입", "동사불규칙활용", SpacingRule.SPACED),
    *NNG_and_some("소리", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("소리", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("손해", "보", "동사", SpacingRule.SPACED),
    *NNG_and_some("무릎", "꿇", "동사", SpacingRule.SPACED),
    *NNG_and_some("발버둥", "치", "동사", SpacingRule.SPACED),
    *NNG_and_some("사치", "부리", "동사", SpacingRule.SPACED),
    *NNG_and_some("정신", "차리", "동사", SpacingRule.SPACED),
    *NNG_and_some("판가름", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("소름", "돋", "동사불규칙활용", SpacingRule.SPACED),
    *NNG_and_some("이득", "보", "동사", SpacingRule.SPACED),
    *NNG_and_some("뒷짐", "지", "동사", SpacingRule.SPACED),
    *NNG_and_some("약", "올리", "동사", SpacingRule.SPACED),
    *NNG_and_some("주눅", "들", "동사", SpacingRule.SPACED),
    *NNG_and_some("주눅", "들", "보조용언", SpacingRule.SPACED),
    *NNG_and_some("가슴", "뛰", "동사", SpacingRule.SPACED),
    *NNG_and_some("야심", "차", "동사", SpacingRule.SPACED),
    *NNG_and_some("마무리", "짓", "동사규칙활용", SpacingRule.SPACED),
    *NNG_and_some("차이", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("귀", "기울이", "동사", SpacingRule.SPACED),
    *NNG_and_some("소름", "끼치", "동사", SpacingRule.SPACED),
    *NNG_and_some("파투", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("이름", "모르", "동사", SpacingRule.SPACED),
    *NNG_and_some("부정", "타", "동사", SpacingRule.SPACED),
    *NNG_and_some("센스", "있", "형용사", SpacingRule.SPACED),
    *NNG_and_some("정신", "나가", "동사", SpacingRule.SPACED),
    *NNG_and_some("목숨", "걸", "동사", SpacingRule.SPACED),
    *NNG_and_some("골", "때리", "동사", SpacingRule.SPACED),
    *NNG_and_some("산산조각", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("나라", "망하", "동사", SpacingRule.SPACED),
    *NNG_and_some("진", "치", "동사", SpacingRule.SPACED),
    *NNG_and_some("약", "먹", "동사", SpacingRule.SPACED),
    *NNG_and_some("난리", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("귀신", "들리", "동사", SpacingRule.SPACED),
    *NNG_and_some("무리", "짓", "동사규칙활용", SpacingRule.SPACED),
    *NNG_and_some("떼", "짓", "동사규칙활용", SpacingRule.SPACED),
    *NNG_and_some("피", "토하", "동사", SpacingRule.SPACED),
    *NNG_and_some("파탄", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("일단락", "짓", "동사규칙활용", SpacingRule.SPACED),
    *NNG_and_some("골탕", "먹이", "동사", SpacingRule.SPACED),
    *NNG_and_some("탈", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("뼈", "빠지", "동사", SpacingRule.SPACED),
    *NNG_and_some("뜸", "들이", "동사", SpacingRule.SPACED),
    *NNG_and_some("동강", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("동강", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("토막", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("토막", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("못", "박", "동사", SpacingRule.SPACED),
    *NNG_and_some("구멍", "나", "동사", SpacingRule.SPACED),
    *NNG_and_some("구멍", "내", "동사", SpacingRule.SPACED),
    *NNG_and_some("깽판", "치", "동사", SpacingRule.SPACED),
]

_VV_EC_VV = [
    # 붙여 써야 하는 것
    *VV_EC_VV(("내리", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내리", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내리", "동사"), "어다", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내리", "동사"), "어", ("보내", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내리", "동사"), "어", ("놓", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내리", "동사"), "어", ("찍", "동사"), SpacingRule.ATTACHED, "'돌이나 날이 있는 도구 따위로 위에서 아래로 찍다'의 의미인 경우, '내려찍다'로 붙여 써야 합니다."),
    *VV_EC_VV(("내리", "동사"), "어", ("치", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내리", "동사"), "어", ("받", "동사불규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돕", "동사규칙활용"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돕", "동사규칙활용"), "어", ("드리", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("열", "동사"), "어", ("젖히", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("묻", "동사규칙활용"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("찾", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("다니", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("따르", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("따르", "동사"), "어", ("붙", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("따르", "동사"), "어", ("잡", "동사불규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("따르", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("따르", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("데리", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("데리", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("데리", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("데리", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("달리", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("달리", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("날", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("날", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("날", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("날", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("넘", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("내리", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("들", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들리", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("건너", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("건너", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("다그", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("부르", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("부르", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("부르", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("부르", "동사"), "어", ("들이", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("부르", "동사"), "어", ("일으키", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("몰리", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("몰리", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("찾", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쫓", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쫓", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쫓", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쫓", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("밝히", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("알", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("끌", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뽑", "동사불규칙활용"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("풀", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뽑", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("담", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("가리", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("도리", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("바르", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("고르", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("꾀", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED, "'꾀어내다'로 붙여 써야 합니다."),
    *VV_EC_VV(("밀", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("몰", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("몰", "동사"), "어", ("넣", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("짓", "동사규칙활용"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뿜", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("가르", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("건네", "동사"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("모르", "동사"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("알", "동사"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("흐르", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("흐르", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("튀", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰치", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),    
    *VV_EC_VV(("뛰치", "동사"), "어", ("나가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("빠지", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("빠지", "동사"), "어", ("나가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("빠지", "동사"), "어", ("나가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("삐지", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("풀리", "동사"), "어", ("나오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("갈", "동사"), "고", ("닦", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("싸", "동사"), "고", ("돌", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌리", "동사"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌리", "동사"), "어", ("드리", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("지키", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED, None, "'주의깊게 보다'의 의미인 경우 붙여 써야 합니다. '보호해 보다'의 의미인 경우 띄어 써도, 붙여 써도 됩니다."),
    *VV_EC_VV(("뜨", "동사"), "어", ("내려오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("흐르", "동사"), "어", ("넘치", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("구르", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("얻", "동사불규칙활용"), "어", ("맞", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("달라", "동사"), "어", ("붙", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들르", "동사"), "어", ("붙", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("잡", "동사불규칙활용"), "어", ("당기", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("알", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("타", "동사"), "고", ("나", "동사"), SpacingRule.ATTACHED, "'천부적인'의 의미인 경우 '타고나다'로 붙여 써야 합니다."),
    *VV_EC_VV(("잃", "동사"), "어", ("버리", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("오", "동사"), "어", ("닿", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("놓", "보조용언"), "어", ("두", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("우리", "동사"), "어", ("먹", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("살", "동사"), "어", ("남", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("살", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("살", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("살피", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("갈", "동사"), "어", ("입", "동사불규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("가지", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("가지", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("가지", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("가지", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("앞서", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("물", "동사"), "어", ("뜯", "동사불규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("걸리", "동사"), "어", ("들", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("알", "동사"), "어", ("듣", "동사규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("잡", "동사불규칙활용"), "어", ("먹", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("물리", "동사불규칙활용"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("찾", "동사"), "어", ("내", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("이르", "동사불규칙활용"), "어", ("두", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("녹", "동사"), "어", ("내리", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("찢", "동사"), "어", ("발기", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("넘치", "동사"), "어", ("흐르", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("눈여기", "동사"), "어", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들이", "동사"), "어", ("보내", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("부둥키", "동사"), "어", ("안", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("받", "동사불규칙활용"), "어", ("넘기", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("잊", "동사"), "어", ("버리", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("찾", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들이", "동사"), "어다", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("닫", "동사규칙활용"), "어", ("오르", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("틀", "동사"), "어", ("막", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("내버리", "동사"), "어", ("두", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("깎", "동사"), "어", ("내리", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("알", "동사"), "어", ("차리", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("몰", "동사"), "어", ("쉬", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("덮", "동사"), "어", ("쓰", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쏟", "동사"), "어", ("붓", "동사규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("올리", "동사"), "어다", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("찾", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("구르", "동사"), "어", ("떨어지", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("달", "동사"), "라", ("붙", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("집", "동사불규칙활용"), "어", ("삼키", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("집", "동사불규칙활용"), "어", ("던지", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("집", "동사불규칙활용"), "어", ("넣", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("팔", "동사"), "어", ("넘기", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쏟", "동사불규칙활용"), "어", ("붓", "동사규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("털", "동사"), "어", ("놓", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("바라", "동사"), "어", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("지나", "동사"), "어", ("오", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("지나", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("들리", "동사"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("파", "동사"), "고", ("들", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("돌리", "동사"), "어", ("보내", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("얼싸", "동사"), "어", ("안", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("틀", "동사"), "어", ("박히", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뜨", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED, "'헤아려 보다'의 의미인 경우, '떠보다'로 붙여 써야 합니다."),
    *VV_EC_VV(("웃", "동사불규칙활용"), "어", ("넘기", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쓰", "동사"), "어", ("먹", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("쓰", "동사"), "어", ("먹", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("새기", "동사"), "어", ("듣", "동사규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("떠돌", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("넘", "동사"), "어", ("가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("넘", "동사"), "어", ("가", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("다니", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뜨", "동사"), "어", ("다니", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("잡", "동사불규칙활용"), "어", ("먹히", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("두르", "동사"), "어", ("싸", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("늘", "동사"), "어", ("나", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("놀", "동사"), "고", ("먹", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("나가", "동사"), "어", ("떨어지", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("움키", "동사"), "어", ("쥐", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뒤돌", "동사"), "어", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뒤돌", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("팔", "동사"), "어", ("먹", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("생기", "동사"), "어", ("나", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("줄", "동사"), "어", ("들", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뒤집", "동사불규칙활용"), "어", ("쓰", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("일", "동사"), "어", ("나", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("얻", "동사불규칙활용"), "어", ("먹", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("버리", "동사"), "어", ("두", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("몰", "동사"), "어", ("붙이", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("밀리", "동사"), "어", ("나", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("낚", "동사"), "어", ("채", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뒤집", "동사불규칙활용"), "어", ("씌우", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뜯", "동사불규칙활용"), "어", ("씌우", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뜯", "동사불규칙활용"), "어", ("고치", "동사"), SpacingRule.ATTACHED, "'갈아엎다'의 의미라면 '뜯어고치다'로 붙여 써야 합니다."),
    *VV_EC_VV(("움츠리", "동사"), "어", ("들", "동사"), SpacingRule.ATTACHED, "'움츠러들다'로 붙여 써야 합니다."),
    *VV_EC_VV(("쳐들", "동사"), "어", ("오", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("치", "동사"), "어다", ("보", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("알", "동사"), "어", ("채", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("곯", "동사"), "어", ("떨어지", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("뛰", "동사"), "어", ("나가", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("잇", "동사규칙활용"), "어", ("받", "동사불규칙활용"), SpacingRule.ATTACHED),
    *VV_EC_VV(("훑", "동사"), "어", ("보", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("빌리", "동사"), "어", ("주", "보조용언"), SpacingRule.ATTACHED),
    *VV_EC_VV(("갖", "동사"), "다", ("주", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("얹히", "동사"), "어", ("살", "동사"), SpacingRule.ATTACHED),
    *VV_EC_VV(("때리", "동사"), "어", ("눕히", "동사"), SpacingRule.ATTACHED),
    
    # 띄어 써야 하는 것
    *VV_EC_VV(("밀", "동사"), "어", ("넣", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("쌓", "동사"), "어", ("올리", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("따르", "동사"), "어", ("하", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("부리", "동사"), "어", ("먹", "보조용언"), SpacingRule.SPACED),
    *VV_EC_VV(("줍", "동사규칙활용"), "어", ("담", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("꽂", "동사"), "어", ("넣", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("헤치", "동사"), "어", ("나오", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("갖", "동사"), "다", ("붙이", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("맞서", "동사"), "어", ("싸우", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("속", "동사"), "어", ("넘어가", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("먹", "동사"), "어", ("치우", "보조용언"), SpacingRule.SPACED),
    *VV_EC_VV(("솟구치", "동사"), "어", ("나오", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("높이", "동사"), "어", ("부르", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("끌", "동사"), "고", ("가", "보조용언"), SpacingRule.SPACED),
    *VV_EC_VV(("갖", "동사"), "다", ("놓", "보조용언"), SpacingRule.SPACED),
    *VV_EC_VV(("먹", "동사"), "어", ("치우", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("걷", "동사규칙활용"), "어", ("다니", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("놀", "동사"), "러", ("가", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("놀", "동사"), "러", ("오", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("갈", "동사"), "어", ("넣", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("쏟", "동사불규칙활용"), "어", ("넣", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("꺼내", "동사"), "어", ("들", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("말려들", "동사"), "어", ("가", "보조용언"), SpacingRule.SPACED),
    *VV_EC_VV(("빨리", "동사"), "어", ("들어가", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("들", "동사"), "고", ("오", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("갖", "동사"), "고", ("오", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("들", "동사"), "고", ("가", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("미루", "동사"), "어", ("보", "보조용언"), SpacingRule.SPACED),
    *VV_EC_VV(("모이", "동사"), "어", ("살", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("살", "동사"), "어", ("돌아오", "동사"), SpacingRule.SPACED),
    *VV_EC_VV(("두", "동사"), "고", ("가", "동사"), SpacingRule.SPACED),
]

_VX = [
    *rule().id("VX_관형사형전성어미 뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.보조용언), forms({"말"})).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VX_연결어미 뒤_띄어쓰기")
    .tag(Tag.연결어미)
    .AND(tag(Tag.보조용언), forms({"싶", "계시"})).if_not_spaced()
    .msg('\'merge(({form[0]}, "보조용언"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VX_보조사 뒤_띄어쓰기")
    .tag(Tag.보조사)
    .AND(tag(Tag.보조용언), forms({"말"})).if_not_spaced()
    .msg('\'merge(({form[0]}, "보조용언"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VX_목적격조사 뒤_띄어쓰기")
    .tag(Tag.목적격조사)
    .AND(tag(Tag.보조용언), forms({"않"})).if_not_spaced()
    .msg('\'merge(({form[0]}, "보조용언"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VX_선어말어미 시+연결어미 어_뒤_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tags({Tag.동사, Tag.동사파생접미사}).context()
    .tag_form(Tag.선어말어미, "시").context()
    .tag_form(Tag.연결어미, "어").context()
    .tag(Tag.보조용언).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VX_~고 싶어 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "고").context()
    .tag_form(Tag.보조용언, "싶").context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg("'~고 싶어 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~게 해 주다_띄어쓰기")
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.보조사, "도").context().opt()
    .AND(tags({Tag.보조용언, Tag.동사}), form("하"))
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_not_spaced()
    .msg("'~게 해 주다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~야 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "어야")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg("'~야 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~어 하다_띄어쓰기")
    .tag(Tag.동사).context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_~어 ~어 있다_띄어쓰기")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "어").context()
    .tags(TagGroup.용언).if_not_spaced().context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "있").if_not_spaced()
    .msg("'있다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~려 하다_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "려")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려\", \"연결어미\")) 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_일반명사_말다_띄어쓰기")
    .tags({Tag.일반명사})
    .tag_form(Tag.보조용언, "말").if_not_spaced()
    .msg("'말다(마)'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_연결어미_말다_띄어쓰기")
    .AND(tag(Tag.연결어미), NOT(form("자")))
    .tag_form(Tag.보조용언, "말").if_not_spaced()
    .NOT(AND(tags({Tag.연결어미, Tag.종결어미}), forms(({"자", "나"})))).context()
    .msg("'말다(마)'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 말아 줘_띄어쓰기")
    .tag_form(Tag.연결어미, "지").context()
    .tag(Tag.보조사).opt().context()
    .tag_form(Tag.보조용언, "말").context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_not_spaced()
    .msg("'주다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~나 보다_띄어쓰기")
    .tag_form(Tag.연결어미, "나")
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .msg("'~나 보다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~가 보다_띄어쓰기")
    .AND(tags({Tag.연결어미, Tag.종결어미}), forms({"ᆫ가", "은가", "는가"}))
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .msg("'보다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~다 보다_띄어쓰기")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"면", "니까", "니"})).context()
    .msg("'~다 보{form[2]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("VX_어쩌다 보니_띄어쓰기")
    .tag_form(Tag.일반부사, "어쩌다")
    .tag_form(Tag.동사, "보").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"면", "니까", "니"})).context()
    .msg("'어쩌다 보{form[2]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),

    *rule().id("VX_~었다 보다_띄어쓰기")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.종결어미, "다")
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"면", "니까", "니"})).context()
    .msg("'~다 보{form[3]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("VX_이/그/저렇다 보다_띄어쓰기")
    .AND(tag(Tag.형용사규칙활용), forms({"이렇", "저렇", "그렇"})).context()
    .AND(tags({Tag.종결어미, Tag.연결어미}), form("다"))
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .AND(tag(Tag.연결어미), forms({"면", "니까", "니"})).context()
    .msg("'~다 보{form[3]}'batchim(\"으로\",\"로\") 띄어 써야 합니다.")
    .build(),
    
    *rule().id("VX_~어져 있다_띄어쓰기")
    .any().context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "지").context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "있").if_not_spaced()
    .msg("'있다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 못하다_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .any().opt()
    .tag_form(Tag.보조용언, "못하").if_not_spaced()
    .msg("'~지 못하다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_지 못하다_2_붙여쓰기")
    .tag_form(Tag.연결어미, "지").context()
    .any().opt().context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사파생접미사, "하").if_spaced()
    .msg("'~지 못하다'로 붙여 써야 합니다.").build(),

    *rule().id("VX_~다 못하다_띄어쓰기")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.일반부사, "못").if_not_spaced()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'~다 못하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_ㄹ까 봐_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"ᆯ까", "을까"}))
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .msg("'보다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_게 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg("'~게/케 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VX_려 들다_띄어쓰기")
    .tag_form(Tag.연결어미, "려")
    .tag_form(Tag.보조용언, "들").if_not_spaced()
    .msg("'~려 들다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_곤 하다_띄어쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.동사파생접미사})
    .tag_form(Tag.연결어미, "곤")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("곤", "연결어미")) 하다\'로 띄어 써야 합니다.').build(),

    *rule().id("VX_지 않다_띄어쓰기")
    .tag(Tag.보조용언).context()
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .NOT(forms({"는가"})).context()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 않다_2_띄어쓰기")
    .NOT(tags(TagGroup.용언 | {Tag.어근})).context()
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).context()
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 않다_3_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 않다_4_허용 연결어미 지정_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"을려고", "으려고", "고", "어서", "으면", "어야"})).context()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 않다_선어말어미_관형사형전성어미_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.관형사형전성어미, "던").context()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_지 않다_선어말어미_연결어미_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .tag_form(Tag.선어말어미, "었").context()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"다", "지만", "고"})).context()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_~진 않다_띄어쓰기")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조사, "ᆫ")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_~지 않다 보니_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .tag_form(Tag.연결어미, "다").context()
    .tag_form(Tag.보조용언, "보").context()
    .tag_form(Tag.연결어미, "니").context()
    .msg("'않다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_연결어미_보조용언_띄어쓰기")
    .tag_form(Tag.연결어미, "고")
    .AND(tag(Tag.보조용언), forms({"나가", "나", "보", "싶", "있"})).if_not_spaced()
    .msg('\'~고 {form[1]}다\'로 띄어 써야 합니다.').build(),

    *rule().id("VX_ㄹ 법하다_붙여쓰기")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.의존명사, "법")
    .AND(tags({Tag.형용사파생접미사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'법하다'로 붙여 써야 합니다.").build(),

    *rule().id("VX_보조사_보조용언_띄어쓰기")
    .tag(Tag.보조사)
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg('\'하다\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VX_~어 나가다_띄어쓰기")
    .tag_form(Tag.연결어미, "어")
    .AND(tags({Tag.보조용언, Tag.동사}), form("나가")).if_not_spaced()
    .msg("'나가다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_~고자 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "고자")
    .tag_form(Tag.보조용언, "하").if_not_spaced()
    .msg("'~고자 하다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_동사_해지다_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지").if_spaced()
    .msg("'{dform[0]}해지다'로 붙여 써야 합니다.").build(),

    *rule().id("VX_~어 들다_띄어쓰기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "들").if_not_spaced()
    .msg("'~어 들다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_체하다_붙여쓰기")
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.동사파생접미사, "하").if_spaced()
    .msg("'체하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VX_척하다_붙여쓰기")
    .tag_form(Tag.의존명사, "척")
    .AND(tags({Tag.동사파생접미사, Tag.동사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'척하다'로 붙여 써야 합니다.").build(),

    *rule().id("VX_지 않는다_띄어쓰기")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .tag_form(Tag.종결어미, "는다").context()
    .msg("'~지 않는다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_~다시피 하다_띄어쓰기")
    .tag_form(Tag.연결어미, "다시피")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하")).if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~다시피 하다_2_띄어쓰기")
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("다")).context()
    .tag_form(Tag.보조용언, "싶").context()
    .tag_form(Tag.연결어미, "이")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하")).if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_명사_시켜 주다_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "시키").context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_not_spaced()
    .msg("'주다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_명사_시켜 놓다_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "시키").context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "놓").if_not_spaced()
    .msg("'놓다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_명사_해 주다_띄어쓰기")
    .AND(tag(Tag.일반명사), longer(2)).context()
    .tag(Tag.명사파생접미사).opt().context()
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_not_spaced()
    .msg("'주다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_명사_받아 오다_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사불규칙활용, "받").if_not_spaced().context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "오").if_not_spaced()
    .msg("'오다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_명사_되어 가다_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.명사파생접미사, "화").context()
    .tag_form(Tag.동사파생접미사, "되").context()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "가").if_not_spaced()
    .msg("'가다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_~려고 하다_띄어쓰기")
    .AND(tag(Tag.연결어미), forms({"려고", "ᆯ려고"}))
    .AND(tag_form(Tag.보조용언, "하"), longer(1)).if_not_spaced() # kiwi가 삽입하는 토큰 때문에 length 조건 설정
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VX_듯싶다_붙여쓰기")
    .tag_form(Tag.의존명사, "듯")
    .tag_form(Tag.보조용언, "싶").if_spaced()
    .msg("'듯싶다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VX_~다 싶다_띄어쓰기")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.보조용언, "싶").if_not_spaced()
    .NOT(tag_form(Tag.연결어미, "이")).context()
    .msg("'싶다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_법하다_붙여쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"})).context()
    .tag_form(Tag.의존명사, "법")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'법하다'로 붙여 써야 합니다.").build(),

    *rule().id("VX_명사+받아_놓다_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사불규칙활용, "받").if_not_spaced().context()
    .tag_form(Tag.연결어미, "어")
    .tag(Tag.보조용언).if_not_spaced()
    .msg("'merge(({dform[1]}, \"보조용언\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_만하다_띄어쓰기")
    .tag(Tag.보조용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .msg("'만'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_만하다_2_띄어쓰기")
    .any()
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"}))
    .tag_form(Tag.의존명사, "만").if_not_spaced()
    .AND(tags({Tag.형용사파생접미사, Tag.동사, Tag.보조용언}), form("하"))
    .msg("'merge(({dform[0]}, {dtag[0]}), ({form[0]}, \"관형사형전성어미\")) 만하다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_만하다_3_띄어쓰기")
    .tag_form(Tag.목적격조사, "을")
    .tag_form(Tag.보조사, "만").if_not_spaced()
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'을 만하다'로 띄어 써야 합니다.").build(),

    *rule().id("VX_만하다_4_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.보조용언, "만하").if_not_spaced()
    .msg("'만'을 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VX_직하다_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆷ직")
    .tag_form(Tag.보조용언, "하")
    .msg("'~ㅁ 직하다'로 띄어 써야 합니다.").build(),
]

_VA = [
    *rule().id("VA_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"너무", "영"}))
    .tag(Tag.형용사).if_not_spaced()
    .msg('\'merge(({dform[1]}, "형용사"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VA_보조사 뒤_띄어쓰기")
    .AND(tag(Tag.보조사), form("ᆫ"))
    .tag(Tag.형용사).if_not_spaced()
    .msg('\'merge(({dform[1]}, "형용사"), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("VA_형용사규칙활용+연결어미 게 뒤의 용언_띄어쓰기")
    .AND(tag(Tag.형용사규칙활용), forms({"그렇"}))
    .tag_form(Tag.연결어미, "게")
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({form[0]}, "형용사규칙활용"), ({form[1]}, "연결어미")) merge(({dform[2]}, "동사"), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

    *rule().id("VA_일반명사 뒤_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.형용사), forms({"나쁘", "많", "못지않", "좋", "아프", "크", "작"})).if_not_spaced()
    .msg("'{dform[0]} merge(({form[0]}, \"형용사\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),

    *rule().id("VA-I_일반명사 뒤_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.형용사규칙활용), forms({"뜨겁"})).if_not_spaced()
    .msg("'{dform[0]} merge(({form[0]}, \"형용사\"), (\"다\", \"종결어미\"))'로 띄어 써야 합니다.").build(),

    *rule().id("VA_대명사 뒤 특정 형용사_띄어쓰기")
    .tag(Tag.대명사)
    .AND(tag(Tag.형용사), forms({"있"})).if_not_spaced()
    .msg("'merge(({form[0]}, \"형용사\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_명사_명사파생접미사_주격조사 뒤_띄어쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.명사파생접미사).context()
    .tag(Tag.주격조사).context()
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).if_not_spaced()
    .msg("'merge(({dform[0]}, \"형용사\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_~고 ~은_띄어쓰기")
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).context()
    .tag_form(Tag.연결어미, "고")
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).if_not_spaced()
    .AND(tag(Tag.관형사형전성어미), forms({"은", "ᆫ"})).context()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("VA_없다_띄어쓰기")
    .AND(tag(Tag.일반명사), forms(없다_띄어쓰기_set))
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'{dform[0]} 없다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VA_없다_알파벳/숫자_띄어쓰기")
    .tags({Tag.알파벳, Tag.숫자})
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'없다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_없음_띄어쓰기")
    .tags({Tag.일반명사, Tag.명사형전성어미, Tag.명사파생접미사, Tag.숫자, Tag.알파벳})
    .tag_form(Tag.형용사, "없").if_not_spaced()
    .tag_form(Tag.명사형전성어미, "음")
    .msg("'없다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_없다_붙여쓰기")
    .forms(없다_MUST_ATTACHED)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'{form[0]}없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_없다_관형사 억제_붙여쓰기")
    .NOT(tags({Tag.관형사, Tag.관형사형전성어미, Tag.일반명사})).context()
    .forms(없다_SHOULD_ATTACHED)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'{form[0]}없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_없다_동사 관형사형전성어미 허락_붙여쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).context()
    .tags({Tag.관형사, Tag.관형사형전성어미}).context()
    .forms(없다_SHOULD_ATTACHED)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'{form[0]}없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_한없다_붙여쓰기")
    .tag_form(Tag.일반명사, "한")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'한없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_큰 O 없다_띄어쓰기")
    .tag_form(Tag.형용사, "크").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .forms(없다_SHOULD_ATTACHED)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'큰 {form[2]} 없다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_없다_의존명사_띄어쓰기")
    .tag(Tag.의존명사)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'없다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_있다_없다_띄어쓰기")
    .NOT(tag(Tag.관형사)).context()
    .forms(있다_없다_띄어쓰기_set)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'{form[0]} 없다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_있다_띄어쓰기")
    .forms(있다_없다_띄어쓰기_set)
    .form("있").if_not_spaced()
    .msg("'{form[0]} 있다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_있다_특수케이스_띄어쓰기")
    .forms({"쓸모"}) # 쓸모없다는 한 단어지만 쓸모 있다는 한 단어가 아님
    .tag_form(Tag.형용사, "있").if_not_spaced()
    .msg("'{form[0]} 있다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_있다_의존명사_띄어쓰기")
    .AND(tag(Tag.의존명사), forms({"바", "적"}))
    .form("있").if_not_spaced()
    .msg("'{form[0]} 있다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_있다_관형사+의존명사_띄어쓰기")
    .tag(Tag.관형사).context()
    .tag(Tag.의존명사)
    .form("있").if_not_spaced()
    .msg("'{dform[0]} 있다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_있다_관형사형전성어미_O_있+종결어미_띄어쓰기")
    .tag(Tag.관형사형전성어미).context()
    .tag(Tag.일반명사)
    .tag_form(Tag.형용사, "있").if_not_spaced()
    .tag(Tag.종결어미).context()
    .msg("'있다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_명사+명사파생접미사_있다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag(Tag.명사파생접미사)
    .form("있").if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 있다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_명사+명사파생접미사_없다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag(Tag.명사파생접미사)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 없다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_어근+명사파생접미사_있다_띄어쓰기")
    .tag(Tag.어근)
    .tag(Tag.명사파생접미사)
    .form("있").if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 있다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_어근+명사파생접미사_없다_띄어쓰기")
    .tag(Tag.어근)
    .tag(Tag.명사파생접미사)
    .form("없").if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 없다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_체언접두사+일반명사_없다_띄어쓰기")
    .tag(Tag.체언접두사)
    .tag(Tag.일반명사)
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'{dform[0]}{dform[1]} 없다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VA_명사형전성어미_없다_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced()
    .msg("'merge(({dform[0]}, {dtag[1]}), (\"ᆷ\", \"명사형전성어미\")) 없다'로 띄어 써야 합니다.").build(),

        *rule().id("VA_명사형전성어미_없다_띄어쓰기_SUP").sup(2)
        .tag_form(Tag.동사, "변하")
        .tag_form(Tag.명사형전성어미, "ᆷ")
        .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced().build(),

        *rule().id("VA_명사형전성어미_없다_띄어쓰기_SUP_2").sup(2)
        .tag_form(Tag.형용사, "다르")
        .tag_form(Tag.명사형전성어미, "ᆷ")
        .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced().build(),
    
    *rule().id("VA_끊임없다_붙여쓰기")
    .tag_form(Tag.동사, "끊이")
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'끊임없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_틀림없다_붙여쓰기")
    .tag_form(Tag.동사, "틀리")
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'틀림없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_다름없다_붙여쓰기")
    .tags({Tag.접속조사, Tag.부사격조사, Tag.보조사}).context()
    .tag_form(Tag.형용사, "다르")
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .msg("'다름없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_별OO_없다_띄어쓰기")
    .tag_form(Tag.관형사, "별").context()
    .AND(tag(Tag.일반명사), forms({"말씀", "생각", "걱정", "문제", "일"})).if_spaced().context()
    .AND(OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이"))).if_not_spaced()
    .msg("'없다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_같다_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사파생접미사, Tag.대명사, Tag.의존명사, Tag.명사형전성어미})
    .tag_form(Tag.형용사, "같").if_not_spaced()
    .msg("'같다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_OO같다_붙여쓰기")
    .NOT(tags({Tag.관형사형전성어미, Tag.형용사파생접미사, Tag.관형격조사, Tag.접속조사})).context()
    .AND(tag(Tag.일반명사), forms({"불", "굴뚝", "주옥", "실낱", "뚱딴지", "철통", "벼락", "목석", "꿈", "쏜살", "한결", "감쪽", "불꽃", "찰떡", "악착", "철벽"}))
    .tag_form(Tag.형용사, "같").if_spaced()
    .msg("비유적 표현인 경우, '{form[0]}같다'로 붙여 써야 합니다.").build(),
    
        *rule().id("VA_OO같다_붙여쓰기_SUP").sup(2)
        .tag_form(Tag.일반명사, "꿈")
        .tag_form(Tag.형용사, "같").if_spaced()
        .tag_form(Tag.관형사형전성어미, "은")
        .tag_form(Tag.의존명사, "거")
        .tag_form(Tag.보조사, "ᆫ").build(),
 
    *rule().id("VA_힘없다_붙여쓰기")
    .tag_form(Tag.일반명사, "힘")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_spaced()
    .NOT(tag_form(Tag.보조사, "는")).context()
    .NOT(form("힘")).context()
    .msg("'힘없다'로 붙여 써야 합니다.").build(),

        *rule().id("VA_힘없다_붙여쓰기_SUPPRESS").sup(2)
        .tag(Tag.관형격조사).context()
        .tag_form(Tag.일반명사, "힘")
        .tag_form(Tag.일반부사, "없이").if_spaced().build(),
    
    *rule().id("VA_꼴좋다_붙여쓰기")
    .tag_form(Tag.일반명사, "꼴")
    .tag_form(Tag.형용사, "좋").if_spaced()
    .msg("'꼴좋다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_머지않다_붙여쓰기")
    .tag_form(Tag.대명사, "머")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_spaced()
    .msg("'머지않다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_못지않다_붙여쓰기")
    .tag_form(Tag.일반부사, "못")
    .AND(tag_form(Tag.형용사파생접미사, "하"), length(0))
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않").if_spaced()
    .msg("'못지않다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_사이좋다_붙여쓰기")
    .tag_form(Tag.일반명사, "사이")
    .tag_form(Tag.형용사, "좋").if_spaced()
    .msg("'사이좋다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_마지못하다_붙여쓰기")
    .tag_form(Tag.일반명사, "마")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "못하").if_spaced()
    .msg("'마지못하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_너무하다_붙여쓰기")
    .NOT(tag(Tag.목적격조사)).context()
    .tag_form(Tag.일반부사, "너무")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'정도가 심하다'의 의미인 경우 '너무하다'로 붙여 써야 합니다.").build(),

        *rule().id("VA_너무하다_붙여쓰기_SUP").sup(2)
        .tag_form(Tag.일반부사, "너무")
        .tag_form(Tag.동사, "하").context()
        .tag_form(Tag.관형사형전성어미, "ᆯ").context()
        .tag_form(Tag.의존명사, "것").context()
        .tag_form(Tag.주격조사, "이").context()
        .tag_form(Tag.형용사, "없").context().build(),

    *rule().id("VA_배부르다_붙여쓰기")
    .tag_form(Tag.일반명사, "배")
    .tag_form(Tag.형용사, "부르").if_spaced()
    .msg("'배부르다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_좁아터지다_뿥여쓰기")
    .tag_form(Tag.형용사불규칙활용, "좁")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "터지").if_spaced()
    .msg("'좁아터지다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_그럴싸하다_붙여쓰기")
    .tag_form(Tag.어근, "그럴싸")
    .AND(tags({Tag.형용사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'그럴싸하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_약아빠지다_붙여쓰기")
    .tag_form(Tag.형용사, "약")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "빠지").if_spaced()
    .msg("'약아빠지다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_못돼 먹다_or_못 돼먹다_띄어쓰기")
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.형용사파생접미사, "되").if_not_spaced()
    .tag_form(Tag.연결어미, "어").if_not_spaced()
    .tag_form(Tag.보조용언,"먹").if_not_spaced()
    .msg("'못돼 먹다' 또는 '못 돼먹다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_명사_어리다_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tags({Tag.형용사, Tag.동사}), form("어리")).if_not_spaced()
    .msg("'{dform[0]} 어리다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_질_나쁘/좋_다_띄어쓰기")
    .tag_form(Tag.일반명사, "질")
    .AND(tag(Tag.형용사), forms({"나쁘", "좋"})).if_not_spaced()
    .msg("'질 {form[1]}다'로 띄어 써야 합니다.").build(),

    *rule().id("VA_명사_깊다_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.형용사, "깊").if_not_spaced()
    .msg("'{dform[0]} 깊다'로 띄어 써야 합니다.").build(),
    
    *rule().id("VA_형용사_어하다_붙여쓰기")
    .AND(tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용, Tag.형용사파생접미사규칙활용}), NOT(form("있")))
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하").if_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미"), ("하", "보조용언"), ("다", "종결어미"))\'로 붙여 써야 합니다.').build(),

        *rule().id("VA_형용사_어하다_붙여쓰기_SUP").sup(2) # 괜찮아, 괜찮아 하는 사람이
        .AND(tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용, Tag.형용사파생접미사규칙활용}), NOT(form("있"))).context()
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.구분부호, ",").context() 
        .AND(tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용, Tag.형용사파생접미사규칙활용}), NOT(form("있"))).context()
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.보조용언, "하").if_spaced().context().build(),

    # *rule().id("VA_엄청나다_붙여쓰기")
    # .tag_form(Tag.일반부사, "엄청")
    # .tag_form(Tag.동사, "나").if_spaced()
    # .msg("'엄청나다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_귀신같다_붙여쓰기")
    .tag_form(Tag.일반명사, "귀신")
    .tag_form(Tag.형용사, "같").if_spaced()
    .msg("'능력이 뛰어나다'의 의미인 경우, '귀신같다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_보잘것없다_붙여쓰기")
    .tag_form(Tag.동사, "보")
    .tag_form(Tag.관형사형전성어미, "잘")
    .tag_form(Tag.의존명사, "것").if_spaced()
    .tag_form(Tag.형용사, "없")
    .msg("'보잘것없다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_보잘것없다_2_붙여쓰기")
    .tag_form(Tag.동사, "보")
    .tag_form(Tag.관형사형전성어미, "잘")
    .tag_form(Tag.의존명사, "것")
    .tag_form(Tag.형용사, "없").if_spaced()
    .msg("'보잘것없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_못하다_붙여쓰기")
    .tag_form(Tag.보조사, "만").context()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'~만도 못하다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_높다_띄어쓰기")
    .tags({Tag.일반명사})
    .tag(Tag.닫는부호).opt()
    .tag_form(Tag.형용사, "높").if_not_spaced()
    .msg("'높다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VA_분명하다_붙여쓰기")
    .tag_form(Tag.일반부사, "분명")
    .tag_form(Tag.형용사파생접미사, "하").if_spaced()
    .tag_form(Tag.연결어미, "다면").context()
    .msg("'분명하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_오래되다_붙여쓰기")
    .tag_form(Tag.일반부사, "오래")
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'오래되다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_~기 O다")
    .tag_form(Tag.명사형전성어미, "기")
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VA_이러이러하다_붙여쓰기")
    .tag_form(Tag.어근, "이러이러")
    .tag_form(Tag.형용사파생접미사, "하").if_spaced()
    .msg("'이러이러하다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_잘생기다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"얼굴", "외모"})).context()
    .any().context()
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "생기").if_spaced()
    .msg("'잘생기다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_잘생기다_2_붙여쓰기")
    .tag_form(Tag.일반부사, "얼마나").context()
    .tag_form(Tag.일반부사, "잘")
    .tag_form(Tag.동사, "생기").if_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'잘생기다'로 붙여 써야 합니다.").build(),
    
    *rule().id("VA_별다르다_붙여쓰기")
    .tag_form(Tag.관형사, "별")
    .tag_form(Tag.형용사, "다르").if_spaced()
    .msg("'별다르다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_못마땅하다_붙여쓰기")
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.어근, "마땅").if_spaced()
    .tag_form(Tag.형용사파생접미사, "하")
    .msg("'못마땅하다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_못마땅해하다_붙여쓰기").rank(2)
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.어근, "마땅").if_spaced()
    .tag_form(Tag.형용사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하").if_spaced()
    .msg("'못마땅해하다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_얼토당토않다_붙여쓰기")
    .tag_form(Tag.일반부사, "얼토당토")
    .tag_form(Tag.동사, "않").if_spaced()
    .msg("'얼토당토않다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_물샐틈없다_붙여쓰기")
    .tag_form(Tag.일반명사, "물")
    .tag_form(Tag.동사, "새")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "틈")
    .tag_form(Tag.형용사, "없")
    .msg("'물샐틈없다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_그럴듯하다_붙여쓰기")
    .tag_form(Tag.일반부사, "더").context()
    .tag_form(Tag.형용사규칙활용, "그렇")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "듯").if_spaced()
    .tag_form(Tag.형용사파생접미사, "하")
    .msg("'제법 그렇다', '제법 괜찮다'의 의미인 경우 '그럴듯하다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_덜떨어지다_붙여쓰기")
    .tag_form(Tag.일반부사, "덜")
    .tag_form(Tag.동사, "떨어지").if_spaced()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .AND(tag(Tag.일반명사), forms({"행위", "행동"})).context()
    .msg("'부족하다'의 의미라면 '덜떨어지다'로 붙여 써야 합니다.").build(),

    *rule().id("VA_수많다_붙여쓰기")
    .tag_form(Tag.일반명사, "수")
    .tag_form(Tag.형용사, "많").if_spaced()
    .msg("'수많다'로 붙여 써야 합니다.").build(),
]

_NNG_VA = [
    # 붙여 써야 하는 것
    *NNG_and_some("그지", "없", "형용사", SpacingRule.ATTACHED),
    *NNG_and_some("뜻", "깊", "형용사", SpacingRule.ATTACHED),
    *NNG_and_some("보잘것", "없", "형용사", SpacingRule.ATTACHED),
    *NNG_and_some("주의", "깊", "형용사", SpacingRule.ATTACHED),
    *NNG_and_some("폭", "넓", "형용사", SpacingRule.ATTACHED),

    # 띄어 써야 하는 것
    *NNG_and_some("예의", "바르", "형용사", SpacingRule.SPACED),
    *NNG_and_some("골치", "아프", "형용사", SpacingRule.SPACED),
]

_VCP = [
    *rule().id("VCP_이다_선어말어미_붙여쓰기")
    .NOT(tag(Tag.구분부호))
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.선어말어미, "었")
    .msg("'이었/였'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_연결어미_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tag(Tag.연결어미), forms({"라던가"}))
    .msg("'이{form[0]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_보조사_이다_붙여쓰기")
    .tag(Tag.보조사)
    .tag(Tag.긍정지정사).if_spaced()
    .tag(Tag.종결어미)
    .msg('\'merge(("이", "긍정지정사"), ({dform[1]}, "종결어미"))\'batchim("을", "를") 앞 말과 붙여 써야 합니다.').build(),

    *rule().id("VCP_의존명사_VCP_종결어미_붙여쓰기")
    .tag(Tag.의존명사)
    .tag(Tag.닫는부호).opt()
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tag(Tag.종결어미), forms({"ᆸ니다", "잖아"}))
    .msg('\'merge(("이", "긍정지정사"), ({form[0]}, "종결어미"))\'batchim("을", "를") 앞 말과 붙여 써야 합니다.').build(),

    *rule().id("VCP_의존명사_VCP_다_붙여쓰기")
    .AND(tag(Tag.의존명사), forms({"것", "편", "뿐"}))
    .tag(Tag.닫는부호).opt()
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tag(Tag.종결어미), forms({"다"}))
    .msg('\'merge(("이", "긍정지정사"), ({form[0]}, "종결어미"))\'batchim("을", "를") 앞 말과 붙여 써야 합니다.').build(),

    *rule().id("VCP_의존명사_VCP_선어말어미_종결어미_붙여쓰기")
    .tag(Tag.의존명사)
    .tag(Tag.닫는부호).opt()
    .tag(Tag.긍정지정사).if_spaced()
    .tag(Tag.선어말어미)
    .AND(tag(Tag.종결어미), forms({"다", "습니다"}))
    .msg('\'merge(("이", "긍정지정사"), ({dform[1]}, "선어말어미"), ({form[0]}, "종결어미"))\'batchim("을", "를") 앞 말과 붙여 써야 합니다.').build(),
    
    *rule().id("VCP_보조사 뒤_붙여쓰기")
    .tag(Tag.연결어미).context()
    .tag(Tag.보조사)
    .tag_form(Tag.동사, "이").if_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'인'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이기도_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.명사형전성어미, "기")
    .tag_form(Tag.보조사, "도")
    .msg("'(이)기도'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이라도_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "라도")
    .msg("'(이)라도'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_입니다_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.종결어미, "ᆸ니다")
    .msg("'입니다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이란_붙여쓰기")
    .any_batchim()
    .tag(Tag.닫는부호).opt()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.관형사형전성어미, "란")
    .msg("'이란'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_이라는_붙여쓰기")
    .any_batchim()
    .tag(Tag.닫는부호).opt()
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tags({Tag.연결어미, Tag.관형사형전성어미}), form("라는"))
    .msg("'이라는'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_라는_붙여쓰기")
    .no_batchim()
    .tag(Tag.닫는부호).opt()
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tags({Tag.연결어미, Tag.관형사형전성어미}), form("라는"))
    .msg("'라는'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_라는_2_붙여쓰기")
    .no_batchim()
    .tag(Tag.닫는부호).opt()
    .AND(tags({Tag.연결어미, Tag.관형사형전성어미}), form("라는")).if_spaced()
    .msg("'라는'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이라_붙여쓰기")
    .tags({Tag.의존명사, Tag.명사파생접미사}).context()
    .tag(Tag.닫는부호).context().opt()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "라")
    .msg("'이라'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_인_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tag(Tag.의존명사), forms({"듯", "만큼", "것", "거", "셈", "데"})).context()
    .msg("'인'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_~서인지_붙여쓰기")
    .tag_form(Tag.연결어미, "어서")
    .tag_form(Tag.일반명사, "인지").if_spaced()
    .tags(TagGroup.용언 | {Tag.일반부사}).context()
    .msg("'~서인지'로 붙여 써야 합니다.").build(),

    *rule().id("VCP_~서인지_2_붙여쓰기")
    .tag_form(Tag.연결어미, "어서")
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "ᆫ지")
    .msg("'~서인지'로 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_이다_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.종결어미, "다")
    .tag_form(Tag.종결부호, ".").context()
    .msg("'이다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이다_연결어미_붙여쓰기")
    .any()
    .AND(tag(Tag.긍정지정사), longer(1)).if_spaced()
    .tag_form(Tag.연결어미, "다")
    .msg("'이다'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_였었다_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.선어말어미, "었었")
    .msg("'였/이었'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_일_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .msg("'일'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_인가_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "ᆫ가")
    .msg("'인가'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_인데_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("ᆫ데"))
    .msg("'인데'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_인지라_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "ᆫ지라")
    .msg("'인지라'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_임에도_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.보조사, "도").context()
    .msg("'임'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_임을_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.긍정지정사, "이").if_spaced()
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .tag(Tag.목적격조사).context()
    .msg("'임'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이거나_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "거나")
    .msg("'이거나'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이거나_2_붙여쓰기")
    .any()
    .tag_form(Tag.대명사, "이거").if_spaced()
    .tag_form(Tag.보조사, "나").if_not_spaced()
    .msg("'이거나'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_이자_붙여쓰기")
    .any()
    .AND(tag(Tag.긍정지정사), length(1)).if_spaced()
    .tag_form(Tag.연결어미, "자").if_not_spaced()
    .msg("'이자'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_일까_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.종결어미, "ᆯ까")
    .msg("'일까'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_이라며_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "라며")
    .msg("'이라며'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("VCP_이라며_2_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "어야")
    .msg("'이어야'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이기에_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "기에")
    .msg("'이기에'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이므로_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "므로")
    .msg("'이므로'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("VCP_이지만_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "지만")
    .msg("'이지만'을 앞 말과 붙여 써야 합니다.").build(),
]

_VCN = [
    *rule().id("VCN_일반명사 뒤_띄어쓰기")
    .tag(Tag.일반명사)
    .tag(Tag.부정지정사).if_not_spaced()
    .tags({Tag.관형사형전성어미, Tag.명사형전성어미, Tag.종결어미, Tag.연결어미})
    .msg("'아니다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VCN_일반부사 뒤_띄어쓰기")
    .tag(Tag.일반부사)
    .tag(Tag.부정지정사).if_not_spaced()
    .msg("'아니다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VCN_보격조사_띄어쓰기")
    .tag(Tag.보격조사)
    .tag(Tag.부정지정사).if_not_spaced()
    .msg("'아니다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("VCN_주격조사_띄어쓰기")
    .tag(Tag.주격조사)
    .tag(Tag.부정지정사).if_not_spaced()
    .msg("'아니다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VCN_아니면_띄어쓰기")
    .tags(TagGroup.체언)
    .tag(Tag.부정지정사).if_not_spaced()
    .tag_form(Tag.연결어미, "면")
    .tags(TagGroup.체언).context()
    .msg("'아니다'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("VCN_ㄹ 거 아냐_띄어쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "거")
    .tag(Tag.부정지정사).if_not_spaced()
    .tag_form(Tag.종결어미, "야").context()
    .msg("'아니다'를 앞 말과 띄어 써야 합니다.").build(),
]

_MM = [
    *rule().id("MM_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"그저", "다시"}))
    .tag(Tag.관형사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MM_연결어미 뒤_띄어쓰기")
    .tag(Tag.연결어미)
    .tag(Tag.관형사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MM_관형사 뒤_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"어떤"}))
    .tag(Tag.관형사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MM_부사격조사 뒤_띄어쓰기")
    .tag(Tag.부사격조사)
    .tag(Tag.관형사).if_not_spaced()
    .msg('\'{dform[1]}\'batchim("을", "를") 앞 말과 띄어 써야 합니다.').build(),

        *rule().id("MM_부사격조사 뒤_띄어쓰기_SUP").sup(2) # ~만큼이
        .tag(Tag.일반명사)
        .tag_form(Tag.부사격조사, "만큼")
        .tag_form(Tag.관형사, "이")
        .tag(Tag.일반명사)
        .tag(Tag.긍정지정사).build(),

    *rule().id("MM_무슨_뒤_띄어쓰기")
    .tag_form(Tag.관형사, "무슨")
    .NOT(tags({Tag.여는부호, Tag.닫는부호, Tag.종결부호, Tag.구분부호, Tag.인용부호괄호, Tag.기타특수문자, Tag.줄임표})).if_not_spaced()
    .msg("'무슨 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_뭔_뒤_띄어쓰기")
    .tag_form(Tag.관형사, "뭔")
    .NOT(tags({Tag.여는부호, Tag.닫는부호, Tag.종결부호, Tag.구분부호, Tag.인용부호괄호, Tag.기타특수문자, Tag.줄임표})).if_not_spaced()
    .msg("'뭔 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_이그저_뒤_일반명사_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"}))
    .AND(tag(Tag.일반명사), forms({"사람", "자식", "부분", "정도", "말", "문서", "나이대", "노래"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_그 뒤_의존명사_띄어쓰기")
    .tag_form(Tag.관형사, "그")
    .AND(tag(Tag.의존명사), forms({"외"})).if_not_spaced()
    .msg("'{form[0]} {form[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_어느_뒤_띄어쓰기")
    .tag_form(Tag.관형사, "어느")
    .AND(tags({Tag.의존명사, Tag.일반명사}), NOT(form("새"))).if_not_spaced()
    .msg("'어느 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_어느_한_O_띄어쓰기")
    .tag_form(Tag.관형사, "어느").context()
    .tag_form(Tag.관형사, "한")
    .tags({Tag.일반명사, Tag.의존명사}).if_not_spaced()
    .msg("'한 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_아무_뒤_명사_띄어쓰기")
    .tag_form(Tag.관형사, "아무")
    .tags({Tag.일반명사, Tag.의존명사, Tag.대명사}).if_not_spaced()
    .msg("'아무 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_아무_OO_없다_띄어쓰기")
    .tag_form(Tag.관형사, "아무")
    .AND(tag(Tag.일반명사), forms({"문제", "상관", "관계", "재미"}))
    .forms({"없", "없이"}).if_not_spaced()
    .msg("'아무 {form[1]} 없다'로 띄어 써야 합니다.").build(),

    *rule().id("MM_아무_상관_없다_띄어쓰기")
    .tag_form(Tag.관형사, "아무")
    .forms({"상관없", "상관없이"})
    .msg("'아무 상관 없다'로 띄어 써야 합니다.").build(),
    
    *rule().id("MM_아무_OO 하다_띄어쓰기")
    .tag_form(Tag.관형사, "아무")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .any()
    .msg("'아무 {dform[1]} merge((\"하\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),

    *rule().id("MM_전 세계_띄어쓰기")
    .tag_form(Tag.관형사, "전")
    .tag_form(Tag.일반명사, "세계").if_not_spaced()
    .msg("'전 세계'로 띄어 써야 합니다.").build(),

    *rule().id("MM_몇몇_붙여쓰기")
    .tag_form(Tag.관형사, "몇")
    .tag_form(Tag.관형사, "몇").if_spaced()
    .msg("'몇몇'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MM_다른_뒤_띄어쓰기")
    .tag_form(Tag.관형사, "다른")
    .AND(tags({Tag.일반명사, Tag.의존명사}), NOT(form("데"))).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("MM_한두_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.관형사, "두").if_spaced()
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .msg("'한 번 혹은 두 번'의 의미인 경우, '한두'로 붙여 써야 합니다.").build(),

    *rule().id("MM_하나둘_붙여쓰기")
    .tag_form(Tag.수사, "하나")
    .tag_form(Tag.수사, "둘").if_spaced()
    .tag_form(Tag.명사파생접미사, "씩").context()
    .msg("'하나둘'로 붙여 써야 합니다.").build(),

    *rule().id("MM_두세_붙여쓰기")
    .tag_form(Tag.관형사, "두")
    .tag_form(Tag.관형사, "세").if_spaced()
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .msg("'두세'로 붙여 써야 합니다.").build(),

    *rule().id("MM_별의별_붙여쓰기")
    .tag_form(Tag.일반명사, "별")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.관형사, "별").if_spaced()
    .msg("'별의별'로 붙여 써야 합니다.").build(),

    *rule().id("MM_한_뒤_띄어쓰기")
    .tag_form(Tag.관형사, "단").context()
    .tag_form(Tag.관형사, "한")
    .tag(Tag.의존명사).if_not_spaced()
    .msg("'한 {dform[1]}'batchim(\"으로\", \"로\") 띄어 써야 합니다.").build(),
    
    *rule().id("MM_매 턴_띄어쓰기")
    .tag_form(Tag.일반명사, "매턴")
    .msg("'매 턴'으로 띄어 써야 합니다.").build(),
    
    *rule().id("MM_이런저런_붙여쓰기")
    .tag_form(Tag.관형사, "이런")
    .tag_form(Tag.관형사, "저런").if_spaced()
    .msg("'이런저런'으로 붙여 써야 합니다.").build(),

    *rule().id("MM_또 다른_띄어쓰기")
    .tag_form(Tag.일반부사, "또")
    .tag_form(Tag.관형사, "다른").if_not_spaced()
    .msg("'또 다른'으로 띄어 써야 합니다.").build(),

    *rule().id("MM_단 한_띄어쓰기")
    .tag_form(Tag.관형사, "단")
    .tag_form(Tag.관형사, "한").if_not_spaced()
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .msg("'한'을 앞 말과 띄어 써야 합니다.").build(),
]

_MAG = [
    *rule().id("MAG_명사 뒤_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.의존명사, Tag.명사파생접미사, Tag.대명사})
    .AND(tag(Tag.일반부사), forms({"내내", "안", "또한", "좀", "그대로", "멋대로", "및", "왈", "못", "역시", "또한", "또는", "가까이", "즉시"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_의존명사 뒤_띄어쓰기")
    .tag(Tag.의존명사)
    .AND(tag(Tag.일반부사), forms({"다시", "더", "다"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_보조사뒤_띄어쓰기")
    .tag(Tag.보조사)
    .AND(tag(Tag.일반부사), NOT(form("즉슨"))).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_부사격조사 뒤_띄어쓰기")
    .tag(Tag.부사격조사)
    .AND(tag(Tag.일반부사), forms({"매우", "함께"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_연결어미뒤_띄어쓰기")
    .tag(Tag.연결어미)
    .AND(tag(Tag.일반부사), forms({"안", "잠깐"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_일반부사뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"아주", "제일", "가장", "한발", "점점", "멀리", "약간", "훨씬", "아마"}))
    .tag(Tag.일반부사).if_not_spaced()
    .msg('\'{form[0]} {dform[1]}\'batchim("으로", "로") 띄어 써야 합니다.').build(),

    *rule().id("MAG_접속부사 뒤_띄어쓰기")
    .AND(tag(Tag.접속부사), forms({"근데"}))
    .tag(Tag.일반부사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_관형사형전성어미 뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .AND(tag(Tag.일반부사), forms({"마냥", "내내"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_관형사 뒤_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"몇"}))
    .tag(Tag.일반부사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_수사 뒤_띄어쓰기")
    .tag(Tag.수사)
    .AND(tag(Tag.일반부사), forms({"더"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_한번_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .AND(NOT(forms({"더", "을", "씩", "에", "만"})), NOT(tag(Tag.긍정지정사))).context()
    .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).opt().context()
    .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).opt().context()
    .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).opt().context()
    .AND(tag(Tag.연결어미), forms({"면", "으면"})).context()
    .NOT(tag(Tag.수사)).context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),
    
        *rule().id("MAG_한번_붙여쓰기_SUPPRESS").sup_all()
        .forms({"다시", "딱", "최소"})
        .tag_form(Tag.관형사, "한")
        .tag_form(Tag.의존명사, "번").if_spaced()
        .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).context()
        .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).opt().context()
        .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).opt().context()
        .AND(NOT(forms({"더", "을"})), NOT(tag(Tag.긍정지정사))).opt().context()
        .AND(tag(Tag.연결어미), forms({"면", "으면"})).context()
        .build(),
    
    *rule().id("MAG_한번_2_붙여쓰기")
    .NOT(forms({"다시", "딱"})).context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "고").context()
    .tag_form(Tag.보조용언, "나").context()
    .AND(tag(Tag.연결어미), forms({"면", "으면"})).context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_한번_3_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .NOT(form("더")).context()
    .NOT(form("더")).opt().context()
    .NOT(form("더")).opt().context()
    .tag_form(Tag.보조용언, "두").context()
    .tag_form(Tag.연결어미, "어서").context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_한번_4_붙여쓰기")
    .tag_form(Tag.일반부사, "다시")
    .tag_form(Tag.관형사, "한").if_not_spaced()
    .tag_form(Tag.의존명사, "번").if_spaced()
    .msg("'한번'으로 붙여 써야 합니다.").build(),

    *rule().id("MAG_한번_OO 보는 것도 좋다_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "보").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "것").context()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.형용사, "좋").context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),

    *rule().id("MAG_한번_OO 보는 것도 좋다_2_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .tag_form(Tag.동사, "찾아보")
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "것").context()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.형용사, "좋").context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_한번_OO해 보는 것도 좋다_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .tag(Tag.체언접두사).opt().context()
    .tag(Tag.일반명사).context()
    .tag(Tag.동사파생접미사).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "보").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "것").context()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.형용사, "좋").context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),

    *rule().id("MAG_한번_OO해 보자_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.의존명사, "번").if_spaced()
    .tag(Tag.체언접두사).opt().context()
    .tag(Tag.일반명사).context()
    .tag(Tag.동사파생접미사).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "보").context()
    .OR(tag_form(Tag.종결어미, "자"), tag_form(Tag.관형사형전성어미, "자는")).context()
    .msg("'한번'으로 붙여 써야 합니다.").build(),

    *rule().id("MAG_명사_깊이_띄어쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "깊이").if_not_spaced()
    .msg("'{dform[0]} 깊이'로 띄어 써야 합니다.").build(),

    *rule().id("MAG_더욱더_붙여쓰기")
    .tag_form(Tag.일반부사, "더욱")
    .tag_form(Tag.일반부사, "더").if_spaced()
    .msg("'더욱더'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_바로바로_붙여쓰기")
    .tag_form(Tag.일반부사, "바로")
    .tag_form(Tag.일반부사, "바로").if_spaced()
    .msg("'바로바로'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_모두모두_붙여쓰기")
    .tag_form(Tag.일반부사, "모두")
    .tag_form(Tag.일반부사, "모두").if_not_spaced()
    .msg("'모두 모두'로 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_이러나저러나_붙여쓰기")
    .tag_form(Tag.동사, "이러")
    .tag_form(Tag.연결어미, "나")
    .tag_form(Tag.동사, "저러").if_spaced()
    .tag_form(Tag.연결어미, "나")
    .msg("'이러나저러나'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_곤드레만드레_붙여쓰기")
    .form("곤드레")
    .form("만드레").if_spaced()
    .msg("'곤드레만드레'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_기우뚱기우뚱_붙여쓰기")
    .tag_form(Tag.일반부사, "기우뚱")
    .tag_form(Tag.일반부사, "기우뚱").if_spaced()
    .msg("'기우뚱기우뚱'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_만지작만지작_붙여쓰기")
    .tag_form(Tag.일반부사, "만지작")
    .tag_form(Tag.일반부사, "만지작").if_spaced()
    .msg("'만지작만지작'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_~지 못하다_띄어쓰기")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.일반부사, "못").if_not_spaced()
    .msg("'~지 못하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_~다 못해_띄어쓰기")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.보조용언, "못하").if_not_spaced()
    .msg("'~다 못하다'로 띄어 써야 합니다.").build(),

    *rule().id("MAG_하다못해_붙여쓰기")
    .NOT(tag(Tag.일반명사)).context()
    .tag_form(Tag.동사, "하")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.일반부사, "못").if_spaced()
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .msg("'하다못해'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_하다못해_2_붙여쓰기")
    .NOT(tag(Tag.일반명사)).context()
    .tag_form(Tag.동사, "하")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.보조용언, "못하").if_spaced()
    .tag_form(Tag.연결어미, "어")
    .msg("'하다못해'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_밤낮없이_붙여쓰기")
    .tag_form(Tag.일반명사, "밤낮")
    .tag_form(Tag.일반부사, "없이").if_spaced()
    .msg("'밤낮없이'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_O 새 없이_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "새")
    .tag_form(Tag.일반부사, "없이").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆯ", "관형사형전성어미")) 새 없이\'로 띄어 써야 합니다.').build(),

    *rule().id("MAG_마음 편히_띄어쓰기")
    .AND(tag(Tag.일반명사), forms({"맘", "마음"}))
    .tag_form(Tag.일반부사, "편히").if_not_spaced()
    .msg("'{dform[0]} 편히'로 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_다 같이_띄어쓰기")
    .tag_form(Tag.일반부사, "다")
    .tag_form(Tag.일반부사, "같이").if_not_spaced()
    .msg("'다 같이'로 띄어 써야 합니다.").build(),

    *rule().id("MAG_못다_붙여쓰기")
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.일반부사, "다").if_spaced()
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).context().if_spaced()
    .msg("'못다'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_못다_2_붙여쓰기")
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.일반부사, "다").if_spaced()
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}).if_not_spaced()
    .msg('\'못다 merge(({dform[2]}, {dtag[2]}), ("다", "종결어미"))\'로 붙여 써야 합니다.').build(),

    *rule().id("MAG_남김없이_붙여쓰기")
    .tag_form(Tag.동사, "남기")
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .tag_form(Tag.일반부사, "없이").if_spaced()
    .msg("'남김없이'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_종종_뒤_띄어쓰기_1")
    .tag_form(Tag.일반부사, "종종")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_종종_뒤_2_띄어쓰기")
    .tag_form(Tag.일반부사, "종종").context()
    .tag(Tag.닫는부호)
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).if_not_spaced()
    .msg("'merge(({dform[1]}, {dtag[1]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_잘못_뒤_띄어쓰기")
    .tag_form(Tag.일반부사, "잘못")
    .AND(tags(TagGroup.용언 | {Tag.부정지정사}), NOT(forms({"하", "되"}))).if_not_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAG_별다른_OO_없이_띄어쓰기")
    .tag_form(Tag.형용사, "별다르").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag(Tag.일반명사).context()
    .tag(Tag.보조사).context().opt()
    .tag_form(Tag.일반부사, "없이").if_not_spaced()
    .msg("'없이'를 앞 말과 띄어 써야 합니다.")
    .detail("명사가 '별다른'의 수식을 받고 있으므로 '없이'를 띄어 써야 합니다.").build(),

    *rule().id("MAG_별 O 없이_띄어쓰기")
    .tag_form(Tag.관형사, "별").context()
    .tag(Tag.일반명사).context()
    .tag(Tag.보조사).context().opt()
    .tag_form(Tag.일반부사, "없이").if_not_spaced()
    .msg("'없이'를 앞 말과 띄어 써야 합니다.")
    .detail("명사가 '별'의 수식을 받고 있으므로 '없이'를 띄어 써야 합니다.").build(),

    *rule().id("MAG_별 거리낌 없이_띄어쓰기")
    .tag_form(Tag.관형사, "별").context()
    .tag_form(Tag.일반부사, "거리낌없이")
    .msg("'없이'를 앞 말과 띄어 써야 합니다.")
    .detail("명사가 '별'의 수식을 받고 있으므로 '없이'를 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_덜_동사_띄어쓰기")
    .tag_form(Tag.일반부사, "덜")
    .AND(tags(TagGroup.용언), NOT(form("하"))).if_not_spaced() # '덜하다' 오탐 때문에 분리
    .msg('\'덜 merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

    *rule().id("MAG_오래_동사_띄어쓰기")
    .tag_form(Tag.일반부사, "오래")
    .AND(tags(TagGroup.용언), NOT(forms({"되", "가"}))).if_not_spaced()
    .msg('\'오래 merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

    *rule().id("MAG_안_용언_띄어쓰기")
    .AND(tags({Tag.일반명사, Tag.일반부사}), form("안"))
    .AND(NOT(form("되")), tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용})).if_not_spaced()
    .msg('\'안 merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'로 띄어 써야 합니다.').build(),

    *rule().id("MAG_수사_다_띄어쓰기")
    .AND(tag(Tag.수사), forms({"둘", "셋", "넷"}))
    .tag_form(Tag.일반부사, "다").if_not_spaced()
    .msg("'{form[0]} 다'로 띄어 써야 합니다.").build(),

    *rule().id("MAG_또_한_O_띄어쓰기")
    .form("또") # MAJ로 분석되는 경우가 있음
    .tag_form(Tag.관형사, "한").if_not_spaced()
    .tag(Tag.의존명사).context()
    .NOT(tag(Tag.접속조사)).context()
    .msg("'또 한'으로 띄어 써야 합니다.").build(),
    
    *rule().id("MAG_제아무리_붙여쓰기")
    .tag_form(Tag.대명사, "저")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.일반부사, "아무리").if_spaced()
    .msg("'제아무리'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_따로따로_붙여쓰기")
    .tag_form(Tag.일반부사, "따로")
    .tag_form(Tag.일반부사, "따로").if_spaced()
    .msg("'따로따로'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_매일매일_붙여쓰기")
    .tag_form(Tag.일반부사, "매일")
    .tag_form(Tag.일반부사, "매일").if_spaced()
    .msg("'매일매일'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_때마침_붙여쓰기")
    .tags(TagGroup.전부 - {Tag.관형사형전성어미}).context()
    .tag_form(Tag.일반명사, "때")
    .tag_form(Tag.일반부사, "마침").if_spaced()
    .msg("'때마침'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_이리저리_붙여쓰기")
    .tag_form(Tag.일반부사, "이리")
    .tag_form(Tag.일반부사, "저리").if_spaced()
    .msg("'이리저리'로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_한가득_붙여쓰기")
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반부사, "가득").if_spaced()
    .msg("'한가득'으로 붙여 써야 합니다.").build(),

    *rule().id("MAG_그냥저냥_붙여쓰기")
    .tag_form(Tag.일반부사, "그냥")
    .tag_form(Tag.일반부사, "저냥").if_spaced()
    .msg("'그냥저냥'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_찔끔찔끔_붙여쓰기")
    .tag_form(Tag.일반부사, "찔끔")
    .tag_form(Tag.일반부사, "찔끔").if_spaced()
    .msg("'찔끔찔끔'으로 붙여 써야 합니다.").build(),
    
    *rule().id("MAG_하나같이_붙여쓰기")
    .tag_form(Tag.수사, "하나")
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .tag_form(Tag.일반부사, "영").context()
    .tag(Tag.형용사).context()
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .msg("'하나같이'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_남몰래_붙여쓰기")
    .tag_form(Tag.일반명사, "남")
    .tag_form(Tag.일반부사, "몰래").if_spaced()
    .msg("'남몰래'로 붙여 써야 합니다.").build(),

    *rule().id("MAG_한바탕_붙여쓰기")
    .tag_form(Tag.체언접두사, "한")
    .tag_form(Tag.일반명사, "바탕").if_spaced()
    .msg("'한바탕'으로 붙여 써야 합니다.").build(),
]

_MAJ = [
    *rule().id("MAJ_일반명사 뒤_띄어쓰기")
    .tag(Tag.일반명사)
    .AND(tag(Tag.접속부사), forms({"및"})).if_not_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("MAJ_안 그래도_띄어쓰기")
    .AND(tags({Tag.일반명사, Tag.일반부사}), form("안"))
    .tag_form(Tag.접속부사, "그래도").if_not_spaced()
    .msg("'안 그래도'로 띄어 써야 합니다.").build(),
]

_JC = [
    *rule().id("JC_이며_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.알파벳, Tag.의존명사, Tag.명사형전성어미, Tag.명사파생접미사})
    .tag_form(Tag.접속조사, "이며").if_spaced()
    .msg("'이며'를 앞 말과 붙여 써야 합니다.").build(),    
    
    *rule().id("JC_이며_2_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.알파벳, Tag.의존명사, Tag.명사형전성어미, Tag.명사파생접미사})
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "며")
    .msg("'이며'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JC_과_붙여쓰기")
    .any()
    .tag_form(Tag.접속조사, "과").if_spaced()
    # .tag_form(Tag.구분부호, ",").context()
    .msg("'과'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JC_와_붙여쓰기")
    .any()
    .tag_form(Tag.접속조사, "와").if_spaced()
    # .tag_form(Tag.구분부호, ",").context()
    .msg("'와'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JC_숫자_와과/숫자_띄어쓰기")
    .tag(Tag.숫자).context()
    .AND(tag(Tag.접속조사), forms({"와", "과"}))
    .tag(Tag.숫자).if_not_spaced()
    .msg("'{dform[1]}'을 앞 말과 띄어 써야 합니다.").build(),
]

_JX = [
    *rule().id("JX_복합어_보조용언_띄어쓰기")
    .AND(tag(Tag.일반명사), longer(2)).context()
    .tag(Tag.닫는부호).opt().context()
    .tag(Tag.동사파생접미사).context()
    .tag(Tag.연결어미)
    .AND(tags({Tag.보조용언, Tag.동사}), forms(보조용언_FORMS - {"하"})).if_not_spaced() # ~~해하다 오탐 때문에 '하' 제외
    .msg("'merge(({form[0]}, \"보조용언\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.")
    .detail("보조 용언은 앞 말과 붙여 씀이 허용됩니다. 그러나 본용언이 3음절 이상의 복합어인 경우에는 반드시 띄어 써야 합니다.\n예를 들어 '이해해보다'는 '이해하다'가 '이해+하다'로 이루어진 복합어이므로, 뒤에 오는 보조 용언은 반드시 띄어 써야 합니다.").build(),

    *rule().id("JX_복합동사_보조용언_2_띄어쓰기")
    .AND(tag(Tag.동사), longer(4)).context()
    .tag(Tag.닫는부호).opt().context()
    .tag(Tag.연결어미)
    .AND(tags({Tag.보조용언, Tag.동사}), forms(보조용언_FORMS), longer(1)).if_not_spaced()
    .msg("'merge(({form[0]}, \"보조용언\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.")
    .detail("보조 용언은 앞 말과 붙여 씀이 허용됩니다. 그러나 본용언이 3음절 이상의 복합어인 경우에는 반드시 띄어 써야 합니다.\n예를 들어 '밀어붙여가다'는 '밀어붙이다'가 '밀다+붙이다'로 이루어진 복합어이므로, 뒤에 오는 보조 용언은 반드시 띄어 써야 합니다.")
    .build(),

    *rule().id("JX_복합동사_보조용언_3_띄어쓰기")
    .AND(tag(Tag.동사), forms(복합_3_동사들)).context()
    .tag(Tag.닫는부호).opt().context()
    .tag(Tag.연결어미)
    .AND(tags({Tag.보조용언, Tag.동사}), forms(보조용언_FORMS), longer(1)).if_not_spaced()
    .msg("'merge(({form[1]}, \"보조용언\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.")
    .detail("보조 용언은 앞 말과 붙여 씀이 허용됩니다. 그러나 본용언이 3음절 이상의 복합어인 경우에는 반드시 띄어 써야 합니다.\n예를 들어 '보살펴주다'는 '보살피다'가 '보+살피다'로 이루어진 복합어이므로, 뒤에 오는 보조 용언은 반드시 띄어 써야 합니다.").build(),

    *rule().id("JX_복합어_보조용언_4_띄어쓰기")
    .AND(tag(Tag.일반명사), longer(2)).context()
    .tag(Tag.닫는부호).opt().context()
    .tag_form(Tag.동사, "하").context()
    .tag(Tag.연결어미)
    .AND(tags({Tag.보조용언, Tag.동사}), forms(보조용언_FORMS - {"하"})).if_not_spaced() # ~~해하다 오탐 때문에 '하' 제외
    .msg("'merge(({dform[1]}, \"보조용언\"), (\"다\", \"종결어미\"))'를 앞 말과 띄어 써야 합니다.")
    .detail("보조 용언은 앞 말과 붙여 씀이 허용됩니다. 그러나 본용언이 3음절 이상의 복합어인 경우에는 반드시 띄어 써야 합니다.\n예를 들어 '이해해보다'는 '이해하다'가 '이해+하다'로 이루어진 복합어이므로, 뒤에 오는 보조 용언은 반드시 띄어 써야 합니다.").build(),

    *rule().id("JX_밖에_붙여쓰기")
    .tags(TagGroup.체언 | {Tag.숫자, Tag.명사파생접미사, Tag.부사격조사})
    .tag_form(Tag.보조사, "밖에").if_spaced()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_밖에_2_붙여쓰기")
    .tag(Tag.부사격조사)
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.일반부사, "못").context()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_밖에_없다_붙여쓰기")
    .tag(Tag.명사파생접미사)
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.형용사, "없").context()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_밖에_불과 O밖에_붙여쓰기")
    .tag_form(Tag.일반부사, "불과").context()
    .tag(Tag.숫자).context()
    .tag(Tag.알파벳)
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에")
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),
  
    *rule().id("JX_밖에_밖에 O어 있지 않다_붙여쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에")
    .tag(Tag.일반명사).context()
    .tag(Tag.동사파생접미사).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "있").context()
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),
  
    *rule().id("JX_밖에_형용사+일반명사_밖에_없으며_붙여쓰기")
    .tag(Tag.형용사).context()
    .tag(Tag.관형사형전성어미).context()
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에").if_not_spaced()
    .tag_form(Tag.형용사, "없").context()
    .tag_form(Tag.연결어미, "으며").context()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),
 
    *rule().id("JX_밖에_~밖에 안 되는_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.일반부사, "안").context()
    .tag_form(Tag.동사, "되").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),
 
    *rule().id("JX_에서밖에_붙여쓰기")
    .tags(TagGroup.체언 | {Tag.숫자}).context()
    .tag_form(Tag.부사격조사, "에서")
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에").if_not_spaced()
    .tags(TagGroup.용언).context()
    .msg("'에서만'의 의미인 경우, '밖에'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_~수밖에_붙여쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"을", "ᆯ"})).context()
    .tag_form(Tag.의존명사, "수")
    .tag_form(Tag.일반명사, "밖").if_spaced()
    .tag_form(Tag.부사격조사, "에")
    .msg("'수밖에'로 붙여 써야 합니다.").build(),

    *rule().id("JX_라고밖에_붙여쓰기")
    .tag_form(Tag.연결어미, "라고")
    .tag_form(Tag.보조사, "밖에").if_spaced()
    .msg("'밖에'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_조차_붙여쓰기")
    .tags(TagGroup.체언 | {Tag.명사파생접미사})
    .tag_form(Tag.보조사, "조차").if_spaced()
    .msg("'조차'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_조차_알파벳/숫자_붙여쓰기")
    .tags({Tag.알파벳, Tag.숫자})
    .form("조차").if_spaced()
    .msg("'조차'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_조차_명사파생접미사_붙여쓰기")
    .AND(tag(Tag.명사파생접미사), forms("들"))
    .tag_form(Tag.보조사, "조차").if_spaced()
    .msg("'조차'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JX_조차_연결어미_붙여쓰기")
    .tag_form(Tag.연결어미, "는지")
    .tag_form(Tag.보조사, "조차").if_spaced()
    .msg("'조차'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JX_이야말로_띄어쓰기")
    .tags(TagGroup.체언 | {Tag.명사형전성어미}).context()
    .AND(tag(Tag.보조사), forms({"야", "이야"}))
    .form("말").if_spaced()
    .form("로")
    .msg("'~야말로'로 붙여 써야 합니다.").build(),
    
    *rule().id("JX_시도 때도_띄어쓰기")
    .tag_form(Tag.일반명사, "시")
    .tag_form(Tag.보조사, "도")
    .tag_form(Tag.일반명사, "때").if_not_spaced()
    .tag_form(Tag.보조사, "도")
    .msg("'시도 때도'로 띄어 써야 합니다.").build(),
    
    *rule().id("JX_게나마_붙여쓰기")
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.보조사, "나마").if_spaced()
    .msg("'~게나마'로 붙여 써야 합니다.").build(),

    *rule().id("JX_깨나_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.보조사, "깨나").if_spaced()
    .msg("'{dform[0]}깨나'로 붙여 써야 합니다.").build(),

    *rule().id("JX_치고_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사})
    .tag_form(Tag.보조사, "치고").if_spaced()
    .msg("'치고'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_만_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사})
    .tag_form(Tag.보조사, "만").if_spaced()
    .msg("'~정도'의 의미인 경우, '만'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_만_CERTAINS_붙여쓰기").rank(2)
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사, Tag.일반부사})
    .tag_form(Tag.보조사, "만").if_spaced()
    .tag_form(Tag.부사격조사, "으로").context()
    .tag_form(Tag.보조사, "도").context()
    .msg("'만'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JX_만_CERTAINS_2_붙여쓰기").rank(2)
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사, Tag.일반부사})
    .tag_form(Tag.의존명사, "만").if_spaced()
    .tag_form(Tag.보조사, "은").context()
    .msg("'만'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JX_만_2_붙여쓰기")
    .tag_form(Tag.부사격조사, "에서")
    .form("만").if_spaced()
    .tags(TagGroup.용언).context()
    .msg("'만'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_만_~게만_붙여쓰기")
    .tags({Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).context()
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.보조사, "만").if_spaced()
    .msg("'만'을 앞 말에 붙여 써야 합니다.").build(),

    *rule().id("JX_만 하다_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사})
    .tag_form(Tag.의존명사, "만").if_spaced()
    .tag_form(Tag.형용사파생접미사, "하").if_not_spaced()
    .msg("'~정도'의 의미인 경우, '{dform[0]}만 하다'로 띄어 써야 합니다.").build(),

    *rule().id("JX_~다고만은_붙여쓰기")
    .tag_form(Tag.연결어미, "다고")
    .tag_form(Tag.보조사, "만").if_spaced()
    .msg("'만'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_OO만 하다_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사})
    .form("만").if_spaced()
    .AND(tags({Tag.형용사파생접미사, Tag.동사}), form("하"))
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "것").context()
    .msg("'{dform[0]}만 하다'로 띄어 써야 합니다.").build(),

    *rule().id("JX_OO만 하다_2_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사})
    .tag_form(Tag.형용사파생접미사, "만하")
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.일반명사, "크기").context()
    .msg("'{dform[0]}만 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("JX_OO만 하다_3_붙여쓰기")
    .tag_form(Tag.보조사, "만")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.일반명사, "크기").context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("JX_OO만 하다_4_명사 지정_띄어쓰기")
    .AND(tag(Tag.일반명사), forms(만하다_MUST_ATTACHED_NOUNS)).context()
    .tag_form(Tag.보조사, "만")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'{form[0]}만 하다'로 띄어 써야 합니다.").build(),

    *rule().id("JX_마다_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사})
    .tag_form(Tag.보조사, "마다").if_spaced()
    .msg("'마다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_까지_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사, Tag.연결어미, Tag.알파벳, Tag.숫자, Tag.명사파생접미사})
    .tag_form(Tag.보조사, "까지").if_spaced()
    .msg("'까지'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JX_까지_2_붙여쓰기")
    .tag_form(Tag.의존명사, "살")
    .tag_form(Tag.동사, "까")
    .tag_form(Tag.종결어미, "지만요")
    .msg("'까지'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_대로_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사, Tag.알파벳})
    .tag_form(Tag.보조사, "대로").if_spaced()
    .msg("'대로'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_대로_2_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.명사형전성어미, Tag.대명사, Tag.의존명사, Tag.알파벳})
    .tag_form(Tag.의존명사, "대로").if_spaced()
    .msg("'대로'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_마저_붙여쓰기")
    .any()
    .tag_form(Tag.보조사, "마저").if_spaced()
    .msg("'마저'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_마저_2_붙여쓰기")
    .any()
    .tag_form(Tag.보조사, "마저").if_spaced()
    .AND(tag(Tag.동사), form("놓치")).context()
    .msg("'마저'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_마저_3_붙여쓰기")
    .tag_form(Tag.일반명사, "나머지").context()
    .tag(Tag.수사)
    .form("마저").if_spaced()
    .tag_form(Tag.보조사, "도").context()
    .msg("'마저'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_마저_4_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "마저").if_spaced()
    .tag(Tag.동사).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "버리").context()
    .msg("'마저'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_뿐_붙여쓰기")
    .tags({Tag.의존명사, Tag.일반명사, Tag.명사파생접미사, Tag.대명사})
    .form("뿐").if_spaced()
    .msg("명사 뒤의 '뿐'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_뿐_수사_붙여쓰기")
    .tag(Tag.수사)
    .form("뿐").if_spaced()
    .msg("수사 뒤의 '뿐'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_커녕_붙여쓰기")
    .any()
    .form("커녕").if_spaced()
    .msg("'커녕'을 앞 말과 붙여 써야 합니다.").build(),
        
    *rule().id("JX_부터_붙여쓰기")
    .any()
    .tag_form(Tag.보조사, "부터").if_spaced()
    .msg("'부터'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JX_은/는_붙여쓰기")
    .tag(Tag.알파벳)
    .AND(tag(Tag.보조사), forms({"은", "는"})).if_spaced()
    .msg("'{dform[0]}{form[0]}'으로 붙여 써야 합니다.").build(),

    *rule().id("JX_이나_붙여쓰기")
    .tags({Tag.일반명사, Tag.의존명사, Tag.알파벳})
    .tag_form(Tag.보조사, "이나").if_spaced()
    .msg("'이나'를 앞 말과 붙여 써야 합니다.").build(),
]

_JKB = [
    *rule().id("JKB_붙여쓰기")
    .NOT(tag(Tag.구분부호))
    .AND(tag(Tag.부사격조사), forms({"께", "처럼", "으로", "에서", "보고", "로서", "로써", "같이", "과", "와", "랑", "로", "만큼", "에", "하고", "한테", "으로부터"})).if_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKB_보다_붙여쓰기")
    .tags({Tag.명사형전성어미, Tag.대명사, Tag.일반명사, Tag.고유명사, Tag.명사파생접미사, Tag.알파벳, Tag.의존명사})
    .tag(Tag.닫는부호).opt()
    .tag_form(Tag.부사격조사, "보다").if_spaced()
    .msg("비교의 의미인 '보다'는 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_보다_2_붙여쓰기")
    .tag(Tag.관형사형전성어미).context()
    .AND(tag(Tag.의존명사), NOT(form("등")))
    .tag_form(Tag.일반부사, "보다").if_spaced()
    .msg("비교의 의미인 '보다'는 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_보다_3_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "보다").if_spaced()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.의존명사).opt().context()
    .tag(Tag.목적격조사).opt().context()
    .tag_form(Tag.일반부사, "더").context()
    .msg("비교의 의미인 '보다'는 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_보다_4_붙여쓰기")
    .tag_form(Tag.일반부사, "오히려").context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "보다").if_spaced()
    .msg("비교의 의미인 '보다'는 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKB_보다_5_붙여쓰기")
    .tags({Tag.명사형전성어미, Tag.대명사, Tag.일반명사, Tag.고유명사, Tag.명사파생접미사, Tag.알파벳, Tag.의존명사})
    .tag(Tag.닫는부호).opt()
    .tag_form(Tag.일반부사, "보다").if_spaced()
    .tag(Tag.보조사).if_not_spaced().context()
    .msg("비교의 의미인 '보다'는 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_만큼_붙여쓰기")
    .tags({Tag.명사형전성어미, Tag.대명사, Tag.일반명사, Tag.고유명사, Tag.명사파생접미사})
    .tag(Tag.닫는부호).opt()
    .tag_form(Tag.의존명사, "만큼").if_spaced()
    .msg("'앞 말과 동등한 정도로'의 뜻인 '만큼'은 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_만큼_2_붙여쓰기")
    .tag_form(Tag.기타특수문자, "%")
    .form("만큼").if_spaced() # 의존명사로 분석되는 경우도 있어서
    .msg("'만큼'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_만큼_3_붙여쓰기")
    .AND(tag(Tag.연결어미), forms({"어서"}))
    .form("만큼").if_spaced()
    .msg("'만큼'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_체언앞_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.알파벳, Tag.숫자}).context()
    .AND(tag(Tag.부사격조사), forms({"와", "으로", "로"}))
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "연결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("JKB_에_용언앞_띄어쓰기")
    .tags({Tag.일반명사, Tag.고유명사}).context()
    .tag_form(Tag.부사격조사, "에")
    .AND(tags(TagGroup.용언), NOT(form("서"))).if_not_spaced() # ~에서를 토크나이저가 잘못 분해하는 일이 많아서 억제
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "연결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("JKB_같이_붙여쓰기")
    .tags({Tag.일반명사, Tag.명사파생접미사})
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .tags(TagGroup.용언).context()
    .tag(Tag.연결어미).context()
    .tag(Tag.보조용언).context()
    .tag_form(Tag.종결어미, "ᆫ다").context()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

        *rule().id("JKB_같이_붙여쓰기_SUPPRESS").sup(2)
        .tag_form(Tag.일반명사, "때").context()
        .tag_form(Tag.일반부사, "같이").if_spaced()
        .tag_form(Tag.동사, "가").context().build(),

    *rule().id("JKB_같이_2_붙여쓰기")
    .tags({Tag.일반명사, Tag.명사파생접미사})
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "지").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_같이_3_붙여쓰기")
    .tag(Tag.일반명사).context()
    .tags({Tag.명사파생접미사})
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

        *rule().id("JKB_같이_3_붙여쓰기_SUP").sup(2)
        .tag_form(Tag.일반명사, "며칠").context()
        .tag_form(Tag.명사파생접미사, "간").context()
        .tag_form(Tag.일반부사, "같이").if_spaced()
        .tag_form(Tag.일반명사, "생활").context()
        .tag_form(Tag.동사파생접미사, "하").context().build(),

    *rule().id("JKB_같이_4_형용사한_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "같이")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_같이_~라도 한 것 같이_붙여쓰기")
    .tag_form(Tag.연결어미, "라도").context()
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "것")
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_같이_마치 ~같이_붙여쓰기")
    .tag_form(Tag.일반부사, "마치").context()
    .tag(Tag.일반명사).context().opt()
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_같이_~같이 생각하다_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반부사, "같이").if_spaced()
    .tag_form(Tag.일반명사, "생각").context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'~처럼'의 의미인 경우, '같이'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_과 뒤_띄어쓰기")
    .tag_form(Tag.부사격조사, "과")
    .tags(TagGroup.용언).if_not_spaced()
    .tag(Tag.관형사형전성어미).context()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),

    *rule().id("JKB_으로부터_붙여쓰기")
    .tags(TagGroup.체언)
    .tag_form(Tag.부사격조사, "으로부터").if_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKB_에게_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.부사격조사, "에게").if_spaced()
    .tag_form(Tag.보조사, "도").context()
    .msg("'에게'를 앞 말과 붙여 써야 합니다.").build(),
]

_JKC = [
    *rule().id("JKC_알파벳_보격조사_붙여쓰기")
    .tag(Tag.알파벳)
    .tag(Tag.보격조사).if_spaced()
    .msg("'{dform[0]}{dform[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
]

_JKS = [
    *rule().id("JKS_뒤에 오는 용언 띄어쓰기")
    .tag(Tag.주격조사)
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
    
    *rule().id("JKS_알파벳_주격조사_붙여쓰기")
    .tag(Tag.알파벳)
    .tag(Tag.주격조사).if_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKS_주격조사_붙여쓰기")
    .any()
    .tag(Tag.주격조사).if_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
]

_JKO = [
    *rule().id("JKO_알파벳_붙여쓰기")
    .tag(Tag.알파벳)
    .tag(Tag.목적격조사).if_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKO_닫는부호_붙여쓰기")
    .tags({Tag.알파벳, Tag.일반명사, Tag.고유명사, Tag.명사파생접미사, Tag.대명사, Tag.의존명사}).context()
    .tag(Tag.닫는부호)
    .tag(Tag.목적격조사).if_spaced()
    .msg("'{dform[0]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKO_종결어미_붙여쓰기")
    .AND(tag(Tag.종결어미), forms({"는구나"}))
    .tag(Tag.목적격조사).if_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKO_종결어미_opt_붙여쓰기")
    .AND(tag(Tag.종결어미), forms({"는구나"}))
    .tag(Tag.닫는부호)
    .tag(Tag.목적격조사).if_spaced()
    .msg("'{dform[2]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKO_를_붙여쓰기")
    .tag(Tag.고유명사)
    .tag_form(Tag.목적격조사, "를").if_spaced()
    .msg("'를'을 앞 말과 붙여 써야 합니다.").build(),
]

_JKQ = [
    *rule().id("JKQ_붙여쓰기")
    .tags({Tag.닫는부호, Tag.알파벳})
    .tag(Tag.인용격조사).if_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKQ_라고_붙여쓰기")
    .tags(TagGroup.전부 - {Tag.구분부호})
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("라고"))
    .msg("'라고'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("JKQ_라고_붙여쓰기")
    .tags({Tag.닫는부호, Tag.알파벳, Tag.종결어미})
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("라고"))
    .msg("'라고'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("JKQ_라고_뒤_용언_띄어쓰기")
    .tag_form(Tag.인용격조사, "라고")
    .tags(TagGroup.용언).if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("다", "종결어미"))\'를 앞 말과 띄어 써야 합니다.').build(),
]

_EF = [
    *rule().id("EF_종결어미_붙여쓰기")
    .NOT(tags({Tag.여는부호, Tag.닫는부호, Tag.종결부호, Tag.구분부호, Tag.인용부호괄호, Tag.기타특수문자, Tag.긍정지정사}))
    .tag(Tag.종결어미).if_spaced()
    .NOT(tag(Tag.접속조사)).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),

        *rule().id("EF_종결어미_붙여쓰기_SUP").sup(2)
        .NOT(tags({Tag.여는부호, Tag.닫는부호, Tag.종결부호, Tag.구분부호, Tag.인용부호괄호, Tag.기타특수문자, Tag.긍정지정사})).context()
        .tag_form(Tag.종결어미, "게").if_spaced()
        .NOT(tag(Tag.접속조사)).context().build(),

    *rule().id("EF_종결어미_1_붙여쓰기")
    .NOT(tags({Tag.여는부호, Tag.닫는부호, Tag.종결부호, Tag.구분부호, Tag.인용부호괄호, Tag.기타특수문자}))
    .AND(tag(Tag.긍정지정사), length(0)).if_spaced()
    .tag(Tag.종결어미)
    .NOT(tag(Tag.접속조사)).context()
    .msg("'{dform[2]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_종결어미_2_붙여쓰기")
    .NOT(tags({Tag.여는부호, Tag.닫는부호, Tag.종결부호, Tag.구분부호, Tag.인용부호괄호, Tag.기타특수문자}))
    .AND(tag(Tag.긍정지정사), longer(1)).if_spaced()
    .tag(Tag.종결어미)
    .NOT(tag(Tag.접속조사)).context()
    .msg("'이{dform[2]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_군_붙여쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"라는", "다는", "는"}))
    .form("군").if_spaced()
    .NOT(tag(Tag.일반명사)).if_not_spaced().context()
    .msg("'-군'은 어미이므로, 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_군_2_붙여쓰기")
    .tag_form(Tag.연결어미, "라는")
    .form("군").if_spaced()
    .NOT(tag(Tag.일반명사)).if_not_spaced().context()
    .msg("'-군'은 어미이므로, 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_군그래_붙여쓰기")
    .AND(tag(Tag.연결어미), forms({"는군", "군"}))
    .tag_form(Tag.감탄사, "그래").if_spaced()
    .msg("'~군 뒤의 '그래'는 어미이므로 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_잖아_붙여쓰기")
    .tags({Tag.대명사, Tag.일반명사, Tag.고유명사})
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tag(Tag.종결어미), forms({"잖아", "잖아요"}))
    .msg("'{dform[0]}{form[0]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("EF_인가요_붙여쓰기")
    .tags({Tag.대명사, Tag.일반명사, Tag.명사파생접미사, Tag.명사형전성어미}).context()
    .tag(Tag.긍정지정사)
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.동사, "가").if_spaced()
    .tag_form(Tag.종결어미, "어요")
    .msg("'~인가요'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EF_랬는데_붙여쓰기")
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.종결어미, "랬는데")
    .msg("'~랬는데'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EF_걸_붙여쓰기")
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.의존명사, "거")
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.종결부호, "?").context()
    .msg("'걸'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_걸_2_붙여쓰기")
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "지").context()
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "거")
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.종결부호, ".").context()
    .msg("'걸'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_걸_3_붙여쓰기")
    .AND(tag(Tag.연결어미), forms({"지", "ᆫ지"})).context()
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "거").if_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .AND(tag(Tag.종결부호), forms({".", "..."})).context()
    .msg("'걸'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EF_걸_4_붙여쓰기")
    .AND(tag(Tag.연결어미), forms({"지", "ᆫ지"})).context()
    .tags(TagGroup.용언).context()
    .tag_form(Tag.종결어미, "ᆯ걸").if_spaced()
    .AND(tag(Tag.종결부호), forms({".", "..."})).context()
    .msg("'걸'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EF_걸_5_붙여쓰기")
    .tag_form(Tag.의존명사, "수").context()
    .tag_form(Tag.형용사, "없").context()
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.의존명사, "거").if_spaced()
    .tag_form(Tag.목적격조사, "ᆯ").context()
    .msg("'걸'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EF_ㄹ까요_붙여쓰기")
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.동사, "까").if_spaced()
    .tag_form(Tag.종결어미, "어요")
    .msg("'까요'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EF_ㄹ지어다_붙여쓰기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "지어").if_spaced()
    .AND(tag_form(Tag.긍정지정사, "이"), length(0))
    .tag_form(Tag.종결어미, "다")
    .msg("'지어다'를 앞 말에 붙여 써야 합니다.").build(),
]

_EC = [
    *rule().id("EC_지_붙여쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "는", "을"}))
    .AND(tags({Tag.일반명사, Tag.의존명사, Tag.대명사}), form("지")).if_spaced()
    .NOT(tag(Tag.명사파생접미사)).context()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_지_2_붙여쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_spaced()
    .tags({Tag.목적격조사, Tag.부사격조사}).context()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_지_3_붙여쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_spaced()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "라").context()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_ㄹ지_붙여쓰기")
    .tag_form(Tag.의존명사, "거").context()
    .tag_form(Tag.목적격조사, "ᆯ")
    .tag_form(Tag.대명사, "지").if_spaced()
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.동사, "모르").context()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_ㄴ지_붙여쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "지").if_spaced()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_ㄴ지_뭐가 ㄴ지_붙여쓰기")
    .tag_form(Tag.대명사, "뭐").context()
    .tag_form(Tag.주격조사, "가").context()
    .tag(Tag.일반부사).opt().context()
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}).context()
    .tag(Tag.관형사형전성어미)
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("지")).if_spaced()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_ㄴ지라_붙여쓰기")
    .tag(Tag.동사).context()
    .tag(Tag.관형사형전성어미)
    .AND(tags({Tag.동사, Tag.의존명사}), form("지")).if_spaced()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("라")).context()
    .msg("'지'를 앞 말과 붙여 써야 합니다.").build(),    
    
    *rule().id("EC_ㄴ데_명사_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"출신", "줄임말"})).context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .tag_form(Tag.보조사, "도").context()
    .msg("'데'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_ㄴ가_누군가_붙여쓰기")
    .tag_form(Tag.대명사, "누구")
    .tag_form(Tag.보조사, "ᆫ")
    .tag_form(Tag.일반명사, "가").if_spaced()
    .tags(TagGroup.조사).context()
    .msg("'누군가'로 붙여 써야 합니다.").build(),

    *rule().id("EC_은데_쉼표+그것_붙여쓰기")
    .tag(Tag.형용사).context()
    .tag_form(Tag.관형사형전성어미, "은")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .tag_form(Tag.구분부호, ",").context()
    .tag_form(Tag.대명사, "그거").context()
    .msg("'데'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_지만_붙여쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "지만").if_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"지만\", \"연결어미\"))'으로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_자마자_붙여쓰기")
    .tag_form(Tag.연결어미, "자")
    .tag_form(Tag.일반명사, "마자").if_spaced()
    .msg("'~자마자'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_거라고_거래서_붙여쓰기")
    .tag_form(Tag.의존명사, "거")
    .tag(Tag.긍정지정사).if_spaced()
    .AND(tag(Tag.연결어미), forms({"라고", "래서"}))
    .msg("'~래서', '랬'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_거나_붙여쓰기")
    .tag_form(Tag.보조사, "거나").if_spaced()
    .msg("'~거나'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_곱디곱다_붙여쓰기")
    .tag_form(Tag.형용사규칙활용, "곱")
    .tag_form(Tag.연결어미, "디")
    .tag_form(Tag.형용사규칙활용, "곱").if_spaced()
    .msg("'곱디곱다'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_차디차다_붙여쓰기")
    .tag_form(Tag.형용사, "차")
    .tag_form(Tag.연결어미, "디")
    .tag_form(Tag.형용사, "차").if_spaced()
    .msg("'차디차다'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_크디크다_붙여쓰기")
    .tag_form(Tag.형용사, "크")
    .tag_form(Tag.연결어미, "디")
    .tag_form(Tag.형용사, "크").if_spaced()
    .msg("'크디크다'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_고서_붙여쓰기")
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.부사격조사, "서").if_spaced()
    .any().opt()
    .tag_form(Tag.연결어미, "라도")
    .msg("'~하고서라도'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_고서_2_붙여쓰기")
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "고")
    .form("서").if_spaced()
    .AND(tags({Tag.보조사, Tag.연결어미}), form("라도"))
    .msg("'~하고서라도'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_ㄹ수록_붙여쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용, Tag.긍정지정사, Tag.보조용언, Tag.동사파생접미사, Tag.형용사파생접미사})
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "수록").if_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"ᆯ수록\", \"연결어미\"))'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),

    *rule().id("EC_을수록_붙여쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용, Tag.긍정지정사, Tag.보조용언, Tag.동사파생접미사, Tag.형용사파생접미사})
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.일반명사, "수록").if_spaced()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"을수록\", \"연결어미\"))'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),

    *rule().id("EC_을수록_2_붙여쓰기")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용, Tag.긍정지정사, Tag.보조용언, Tag.동사파생접미사, Tag.형용사파생접미사})
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.의존명사, "수").if_spaced()
    .tag_form(Tag.일반명사, "록")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"을수록\", \"연결어미\"))'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),

    *rule().id("EC_ㄴ들_붙여쓰기")
    .tags(TagGroup.용언 | {Tag.긍정지정사})
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tags({Tag.명사파생접미사, Tag.동사}), form("들")).if_spaced()
    .NOT(tags(TagGroup.조사)).context()
    .msg('\'~다고 할지라도\'의 의미인 경우, \'merge(({dform[0]}, {dtag[0]}), ("ᆫ들", "연결어미"))\'로 붙여 써야 합니다.').build(),

    *rule().id("EC_ㄴ들_선어말어미_붙여쓰기")
    .tags(TagGroup.용언 | {Tag.긍정지정사})
    .tag(Tag.선어말어미)
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.명사파생접미사, "들").if_spaced()
    .NOT(tags(TagGroup.조사)).context()
    .msg('\'~다고 할지라도\'의 의미인 경우, \'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, "선어말어미"), ("ᆫ들", "연결어미"))\'로 붙여 써야 합니다.').build(),

    *rule().id("EC_은들_붙여쓰기")
    .tags(TagGroup.용언 | {Tag.긍정지정사})
    .tag_form(Tag.관형사형전성어미, "은")
    .tag_form(Tag.명사파생접미사, "들").if_spaced()
    .NOT(tags(TagGroup.조사)).context()
    .msg('\'~다고 할지라도\'의 의미인 경우, \'merge(({dform[0]}, {dtag[0]}), ("은들", "연결어미"))\'로 붙여 써야 합니다.').build(),

    *rule().id("EC_라 한들_붙여쓰기")
    .tag_form(Tag.긍정지정사, "이").context()
    .tag_form(Tag.연결어미, "라").context()
    .tag_form(Tag.관형사, "한")
    .form("들").if_spaced()
    .msg("'~다고 할지라도'의 의미인 경우, '~한들'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_ㄹ지언정_붙여쓰기")
    .any()
    .tag_form(Tag.연결어미, "지언정").if_spaced()
    .msg("'지언정'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_면서_붙여쓰기")
    .tag_form(Tag.연결어미, "면서").if_spaced()
    .msg("'면서'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("EC_라고_붙여쓰기")
    .tag(Tag.닫는부호)
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "라고")
    .msg("'라고'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_~셔서_붙여쓰기")
    .tag_form(Tag.선어말어미, "시")
    .tag_form(Tag.연결어미, "어")
    .form("서").if_spaced()
    .tag(Tag.일반명사).context()
    .msg("'~셔서'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_ㄹ뿐더러_붙여쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"}))
    .tag_form(Tag.의존명사, "뿐").if_spaced()
    .tag_form(Tag.부사격조사, "더러").if_not_spaced() # '뿐더러'의 형태만 찾도록 붙여 썼을 때만 OK
    .msg("'뿐더러'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_고_뒤_명사_띄어쓰기")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.연결어미, "고")
    .tag(Tag.일반명사).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("EC_~건 ~건_띄어쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "건")
    .tags(TagGroup.용언).if_not_spaced()
    .tag_form(Tag.연결어미, "건")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("건", "연결어미")) merge(({dform[2]}, {dtag[2]}), ("건", "연결어미"))\'으로 띄어 써야 합니다.').build(),
    
    *rule().id("EC_~ㄴ즉슨_붙여쓰기")
    .tag_form(Tag.보조사, "는").context()
    .tag_form(Tag.일반부사, "즉슨").if_spaced()
    .msg("'즉슨'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_~ㄴ즉슨_2_붙여쓰기")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "즉슨").if_spaced()
    .msg("'즉슨'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_게끔_붙여쓰기")
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.동사, "끄").if_spaced()
    .tag_form(Tag.연결어미, "ᆷ")
    .msg("'게끔'으로 붙여 써야 합니다.").build(),

    *rule().id("EC_게끔_2_붙여쓰기")
    .tag_form(Tag.연결어미, "게")
    .form("끔").if_spaced()
    .msg("'게끔'으로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_는데_붙여쓰기")
    .tag_form(Tag.일반부사, "원래").context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.일반부사, "잘").context()
    .tag_form(Tag.일반부사, "안").context()
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .tag_form(Tag.구분부호, ",").context()
    .msg("'는데'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_는데_2_붙여쓰기")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.의존명사, "데").if_spaced()
    .tag_form(Tag.부사격조사, "에").context().opt()
    .tag_form(Tag.보조사, "도").context()
    .msg("'는데'로 붙여 써야 합니다.").build(),
    
    *rule().id("EC_다고 했지_띄어쓰기")
    .tag_form(Tag.연결어미, "ᆫ다고")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.종결어미, "지").context()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("EC_라면_붙여쓰기")
    .tag(Tag.일반명사).context()
    .tag(Tag.보조사)
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.연결어미, "라면")
    .msg("'라면'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("EC_듯이_붙여쓰기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "듯이").if_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("듯이", "연결어미"))\'로 붙여 써야 합니다.').build(),

    *rule().id("EC_가_붙여쓰기")
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.일반명사, "가").if_spaced()
    .tag_form(Tag.보조용언, "싶").context()
    .msg("'가'를 앞 말에 붙여 써야 합니다.").build(),

    *rule().id("EC_가_2_붙여쓰기")
    .tag_form(Tag.관형사형전성어미, "는")
    .tag_form(Tag.동사, "가").if_spaced()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "싶").context()
    .msg("'가'를 앞 말에 붙여 써야 합니다.").build(),
]

_EP = [
    *rule().id("EP_시_붙여쓰기")
    .any()
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.선어말어미, "시")
    .tags({Tag.연결어미, Tag.종결어미}).if_not_spaced()
    .msg('\'이merge(("시", "선어말어미"), ({dform[3]}, {dtag[3]}))\'batchim("을", "를") 앞 말과 붙여 써야 합니다.').build(),

    *rule().id("EP_~자신다_붙여쓰기")
    .tag_form(Tag.연결어미, "자")
    .tag_form(Tag.동사, "신").if_spaced()
    .tag_form(Tag.종결어미, "다")
    .msg("'~자신다'로 붙여 써야 합니다.").build(),

    *rule().id("EP_~자신다_2_붙여쓰기")
    .tag_form(Tag.연결어미, "자")
    .tag_form(Tag.형용사, "시").if_spaced()
    .tag_form(Tag.종결어미, "ᆫ다")
    .msg("'~자신다'로 붙여 써야 합니다.").build(),

    *rule().id("EP_~자신다_3_붙여쓰기")
    .tag_form(Tag.연결어미, "자고")
    .AND(tag_form(Tag.동사, "하"), length(0))
    .tag_form(Tag.선어말어미, "시").if_spaced()
    .tag_form(Tag.종결어미, "ᆫ다")
    .msg("'~자신다'로 붙여 써야 합니다.").build(),
]

_ETN = [
    *rule().id("ETN_시기_붙여쓰기")
    .tag_form(Tag.선어말어미, "시")
    .tag_form(Tag.명사형전성어미, "기").if_spaced()
    .NOT(tag_form(Tag.목적격조사, "ᆯ")).context()
    .msg("'-시기'로 붙여 써야 합니다.").build(),
    
    *rule().id("ETN_시길_붙여쓰기")
    .tag_form(Tag.선어말어미, "시")
    .tag_form(Tag.명사형전성어미, "기").if_spaced()
    .tag_form(Tag.목적격조사, "ᆯ")
    .msg("'-시길'로 붙여 써야 합니다.").build(),
    
    *rule().id("ETN_이기_붙여쓰기")
    .tag(Tag.일반명사)
    .tag(Tag.긍정지정사).if_spaced()
    .tag_form(Tag.명사형전성어미, "기")
    .msg("'이기/기'를 앞 말과 붙여 써야 합니다.").build(),
]

_ETM = [    
    *rule().id("ETM_ㄴ다는_붙여쓰기")
    .any()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.관형사형전성어미, "다는").if_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}), ("다는", "관형사형전성어미"))\'으로 붙여 써야 합니다.').build(),
    
    *rule().id("ETM_ㄴ다는_2_붙여쓰기")
    .any()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.일반부사, "다").if_spaced()
    .tag_form(Tag.보조사, "는")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}), ("다는", "관형사형전성어미"))\'으로 붙여 써야 합니다.').build(),
    
    *rule().id("ETM_ㄴ다는_3_붙여쓰기")
    .any()
    .tag(Tag.관형사형전성어미)
    .tag_form(Tag.체언접두사, "다").if_spaced()
    .tag_form(Tag.보조사, "는")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}), ("다는", "관형사형전성어미"))\'으로 붙여 써야 합니다.').build(),
    
    *rule().id("ETM_ㄴ다는_4_붙여쓰기")
    .any()
    .tag_form(Tag.종결어미, "ᆫ")
    .tag_form(Tag.관형사형전성어미, "다는").if_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}), ("다는", "관형사형전성어미"))\'으로 붙여 써야 합니다.').build(),
]

_SN = [
    *rule().id("SN_일반부사 뒤_띄어쓰기")
    .AND(tag(Tag.일반부사), forms({"무려"}))
    .tag(Tag.숫자).if_not_spaced()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("SN_날짜_띄어쓰기")
    .tag(Tag.숫자).context()
    .forms(날짜_의존명사_FORMS)
    .tag(Tag.숫자).if_not_spaced()
    .forms(날짜_의존명사_FORMS)
    .msg("'{dform[1]}{dform[2]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("SN_이그저_뒤_띄어쓰기")
    .AND(tag(Tag.관형사), forms({"이", "그", "저"})).context()
    .tag(Tag.숫자).if_not_spaced()
    .tag(Tag.의존명사)
    .msg("'{dform[0]}{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("SN_목적격조사_뒤_숫자_띄어쓰기")
    .tags(TagGroup.체언).context()
    .tag(Tag.목적격조사).context()
    .tag(Tag.숫자).if_not_spaced()
    .msg("'{dform[0]}'을 앞 말과 띄어 써야 합니다.").build(),
    
    *rule().id("SN_주 O일_띄어쓰기")
    .tag_form(Tag.일반명사, "주")
    .tag(Tag.숫자).if_not_spaced()
    .tag_form(Tag.의존명사, "일")
    .msg("'주 {dform[1]}일'로 띄어 써야 합니다.").build(),
    
    *rule().id("SN_약 숫자_띄어쓰기")
    .tag_form(Tag.관형사, "약")
    .tag(Tag.숫자).if_not_spaced()
    .msg("'약 {dform[0]}'으로 띄어 써야 합니다.").build(),

    *rule().id("SN_관형사형전성어미 뒤_띄어쓰기")
    .tag(Tag.관형사형전성어미)
    .tag(Tag.숫자).if_not_spaced()
    .forms(단위일반명사_FORMS | 단위의존명사_FORMS).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("SN_한_숫자_단위_띄어쓰기")
    .tag_form(Tag.관형사, "한")
    .tag(Tag.숫자).if_not_spaced()
    .forms(단위일반명사_FORMS | 단위의존명사_FORMS).context()
    .msg("'{dform[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),
]

_SS = [
    *rule().id("SS_명사 뒤 괄호 띄어쓰기")
    .tags(TagGroup.체언)
    .tag_form(Tag.여는부호, "(").if_spaced()
    .any()
    .any().opt()
    .any().opt()
    .any().opt()
    .any().opt()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag(Tag.긍정지정사).if_not_spaced().context()
    .tag(Tag.관형사형전성어미).context()
    .msg("괄호 앞에 불필요한 띄어쓰기가 있는 것 같습니다.").build(),
]

_XSA = [
    *rule().id("XSA_명사_하다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(하다_XSA_MUST_ATTACHED))
    .tag_form(Tag.형용사파생접미사, "하").if_spaced()
    .msg("'{form[0]}하다'로 붙여 써야 합니다.").build(),

    *rule().id("XSA_일반부사_하다_붙여쓰기")
    .AND(tag(Tag.일반부사), forms(하다_XSA_MAG_MUST_ATTACHED))
    .tag_form(Tag.형용사파생접미사, "하").if_spaced()
    .msg("'{form[0]}하다'로 붙여 써야 합니다.").build(),

    *rule().id("XSA_어근_하다_붙여쓰기")
    .AND(tag(Tag.어근), forms(하다_XSA_XR_MUST_ATTACHED))
    .AND(tags({Tag.형용사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'{form[0]}하다'로 붙여 써야 합니다.").build(),

    *rule().id("XSA_답다_붙여쓰기")
    .NOT(tags({Tag.종결부호, Tag.줄임표}))
    .tag_form(Tag.형용사파생접미사규칙활용, "답").if_spaced()
    .msg("'답다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSA_다운_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "다운")
    .AND(tag(Tag.일반명사), forms({"행보"})).context()
    .msg("'답다'의 의미인 경우 앞 말과 붙여 써야 합니다. 'DOWN'인 경우 무시해 주세요.").build(),
    
    *rule().id("XSA_다운_2_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "다운").if_spaced()
    .tag(Tag.형용사).context()
    .tag(Tag.관형사형전성어미).context()
    .tag(Tag.일반명사).context()
    .msg("'답다'의 의미인 경우 앞 말과 붙여 써야 합니다. 'DOWN'인 경우 무시해 주세요.").build(),

    *rule().id("XSA_뻔하다_붙여쓰기")
    .tag_form(Tag.의존명사, "뻔")
    .AND(tags({Tag.동사, Tag.형용사파생접미사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'뻔하다'로 붙여 써야 합니다.").build(),

    *rule().id("XSA_스럽다_붙여쓰기")
    .any()
    .tag_form(Tag.형용사파생접미사규칙활용, "스럽").if_spaced()
    .msg("'스럽다'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSA_~해하다_붙여쓰기")
    .tags({Tag.어근, Tag.일반명사})
    .tag_form(Tag.형용사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하").if_spaced()
    .msg("'{dform[0]}해하다'로 붙여 써야 합니다.").build(),

        *rule().id("XSA_~해하다_붙여쓰기_SUP").sup_all()
        .tag_form(Tag.일반명사, "단순")
        .tag_form(Tag.형용사파생접미사, "하")
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.보조용언, "하").if_spaced()
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.보조용언, "주").context().build(),
]

_XSN = [
    *rule().id("XSN_관형사형전성어미 뒤_띄어쓰기")
    .AND(tag(Tag.관형사형전성어미), forms({"는", "은", "ᆫ"}))
    .AND(tag(Tag.명사파생접미사), forms({"용"})).if_not_spaced()
    .msg("'{form[1]}'batchim(\"을\", \"를\") 앞 말과 띄어 써야 합니다.").build(),

    *rule().id("XSN_되다_붙여쓰기")
    .AND(tag(Tag.명사파생접미사), forms({"화", "시"}))
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("되")).if_spaced()
    .msg("'되다'를 앞 말과 붙여 써야 합니다.").build(), 

    *rule().id("XSN_되다_체언접두사+일반명사_붙여쓰기")
    .tag(Tag.체언접두사)
    .tag(Tag.일반명사)
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("되")).if_spaced()
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "는"})).context()
    .msg("'되다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_되다_체언접두사+일반명사_2_붙여쓰기")
    .form("재작성")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("되")).if_spaced()
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ", "는"})).context()
    .msg("'되다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.명사형전성어미, Tag.수사})
    .AND(tag(Tag.명사파생접미사), forms({"당", "씩", "들", "부", "뻘", "생", "여", "째", "풍", "께"})).if_spaced()
    .msg("'{form[0]}'batchim(\"을\", \"를\") 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_하다_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(하다_MUST_ATTACHED))
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'하다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_하다_2_붙여쓰기")
    .NOT(tags({Tag.관형사형전성어미, Tag.일반명사, Tag.관형사, Tag.관형격조사, Tag.알파벳})).context()
    .AND(tag(Tag.일반명사), forms(하다_SHOULD_ATTACHED))
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'{form[0]}하다'로 붙여 써야 합니다.").build(),
    
        *rule().id("XSN_하다_2_붙여쓰기_SUP").sup(2)
        .tag(Tag.대명사).context()
        .tag_form(Tag.일반명사, "일")
        .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced().build(),
        
        *rule().id("XSN_하다_2_붙여쓰기_SUP_2").sup(2)
        .tag_form(Tag.관형사, "여러").context()
        .tag_form(Tag.의존명사, "가지").context()
        .tag_form(Tag.일반명사, "일")
        .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced().build(),
        
        *rule().id("XSN_하다_2_붙여쓰기_SUP_3").sup(2)
        .tag(Tag.일반명사).context()
        .tag_form(Tag.동사파생접미사, "하")
        .tag_form(Tag.연결어미, "나").context()
        .tag_form(Tag.동사불규칙활용, "받").context()
        .tag_form(Tag.연결어미, "지").context()
        .tag_form(Tag.보조용언, "않").context().build(),
    
    *rule().id("XSN_하다_3_붙여쓰기")
    .tags({Tag.일반부사, Tag.목적격조사, Tag.주격조사}).context()
    .AND(tag(Tag.일반명사), forms(하다_MAY_ATTACHED))
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'{form[0]}하다'로 붙여 써야 합니다.").build(),

        *rule().id("XSN_하다_3_붙여쓰기_SUP").sup(2)
        .tag(Tag.목적격조사).context()
        .tag_form(Tag.일반부사, "계속").context()
        .tag_form(Tag.동사, "하").if_spaced()
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.보조용언, "먹").context().build(),

    *rule().id("XSN_하다_4_붙여쓰기")
    .AND(tag(Tag.일반명사), longer(3), NOT(forms(하다_DENYS | {"이야기"})))
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'하다'를 앞 말과 붙여 써야 합니다. '역할을 맡다'일 경우 띄어 써 주세요.").build(),

        *rule().id("XSN_하다_4_붙여쓰기_SUPPRESS").sup(2)
        .AND(tag(Tag.일반명사), longer(3), NOT(forms(하다_DENYS)))
        .tag_form(Tag.동사, "하").if_spaced()
        .tag_form(Tag.연결어미, "면").context()
        .tag(Tag.일반부사).context().opt()
        .tag(Tag.일반부사).context().opt()
        .AND(tag(Tag.동사), forms({"떠오르", "생각나", "떠올리"})).context().build(),

        *rule().id("XSN_하다_4_붙여쓰기_SUPPRESS_2").sup(2)
        .tag(Tag.관형사).context()
        .AND(tag(Tag.일반명사), longer(3), NOT(forms(하다_DENYS)))
        .tag_form(Tag.동사, "하").if_spaced().build(),
        
        *rule().id("XSN_하다_4_붙여쓰기_SUPPRESS_3").sup(2)
        .AND(tag(Tag.일반명사), longer(3), NOT(forms(하다_DENYS)))
        .tag_form(Tag.동사, "하").if_spaced()
        .tag_form(Tag.관형사형전성어미, "ᆯ").context()
        .AND(tag(Tag.의존명사), forms({"것", "거"})).context()
        .tag_form(Tag.일반부사, "없이").context().build(),

        *rule().id("XSN_하다_4_붙여쓰기_SUPPRESS_4").sup(2)
        .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.명사파생접미사})
        .tag_form(Tag.동사, "하").if_spaced()
        .tag_form(Tag.연결어미, "면").context()
        .tags({Tag.일반명사, Tag.고유명사, Tag.대명사}).context()
        .tag(Tag.명사파생접미사).opt().context()
        .tag(Tag.관형격조사).opt().context()
        .tag_form(Tag.일반명사, "전유물").context()
        .tag_form(Tag.부사격조사, "로").context().build(),
        
        *rule().id("XSN_하다_4_붙여쓰기_SUPPRESS_5").sup(2)
        .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.명사파생접미사})
        .tag_form(Tag.동사, "하").if_spaced()
        .tag_form(Tag.연결어미, "면").context()
        .tag(Tag.관형사).opt().context()
        .tags({Tag.일반명사, Tag.고유명사, Tag.대명사}).context()
        .tag(Tag.주격조사).context()
        .tag_form(Tag.일반명사, "대표").context()
        .tag_form(Tag.명사파생접미사, "적").context().build(),

        *rule().id("XSN_하다_4_붙여쓰기_SUPPRESS_6").sup(2)
        .tags({Tag.일반명사, Tag.고유명사, Tag.대명사, Tag.명사파생접미사})
        .tag_form(Tag.동사, "하").if_spaced()
        .tag_form(Tag.연결어미, "면").context()
        .tag_form(Tag.일반명사, "생각").build(),
    
    *rule().id("XSN_하다_5_붙여쓰기")
    .tag(Tag.체언접두사)
    .tag(Tag.일반명사)
    .AND(tags({Tag.동사, Tag.형용사파생접미사}), form("하")).if_spaced()
    .msg("'{dform[0]}{dform[1]}하다'로 붙여 써야 합니다.").build(),

    *rule().id("XSN_하다_6_붙여쓰기")
    .tags({Tag.부사격조사, Tag.목적격조사, Tag.보조사}).context()
    .AND(tag(Tag.일반명사), NOT(forms({"본인", "즉시"})))
    .tag_form(Tag.동사, "하").if_spaced()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "것").context()
    .msg("'하다'를 앞 맡에 붙여 써야 합니다.").build(),

    *rule().id("XSN_하다_이야기하다_붙여쓰기")
    .AND(tag(Tag.연결어미), forms({"라", "라고"})).context()
    .tag_form(Tag.일반명사, "이야기")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'하다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_며칠째_붙여쓰기")
    .tag_form(Tag.일반명사, "며칠")
    .tag_form(Tag.명사파생접미사, "째").if_spaced()
    .msg("'며칠째'로 붙여 써야 합니다.").build(),

    *rule().id("XSN_몇_날짜단위_째_붙여쓰기")
    .tag_form(Tag.관형사, "몇").context()
    .forms({"달", "개월", "주", "년", "시간", "분", "초"})
    .tag_form(Tag.명사파생접미사, "째").if_spaced()
    .msg("'째'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_숫자_날짜단위_째_붙여쓰기")
    .tag(Tag.숫자).context()
    .forms({"달", "개월", "주", "년", "시간", "분", "초"})
    .tag_form(Tag.명사파생접미사, "째").if_spaced()
    .msg("'째'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_언제 적_띄어쓰기")
    .tag_form(Tag.일반부사, "언제")
    .form("적").if_not_spaced()
    .msg("'언제 적'으로 띄어 써야 합니다.").build(),

    *rule().id("XSN_당하다_붙여쓰기")
    .AND(tag(Tag.명사파생접미사), NOT(forms({"들", "씩", "째"})))
    .tag_form(Tag.동사, "당하").if_spaced()
    .msg("'당하다'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_껏_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.명사파생접미사, "껏").if_spaced()
    .msg("'{dform[0]}껏'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_쯤_붙여쓰기")
    .NOT(tag(Tag.관형사형전성어미))
    .form("쯤").if_spaced()
    .msg("'쯤'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_경_붙여쓰기")
    .tag(Tag.숫자)
    .AND(tags({Tag.의존명사, Tag.일반명사}), forms({"년", "세기", "월", "일", "시", "분", "초"}))
    .any()
    .tag_form(Tag.명사파생접미사, "경").if_spaced()
    .msg("'{dform[0]}{form[0]} {dform[2]}경'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_경_2_붙여쓰기")
    .tag(Tag.숫자)
    .AND(tags({Tag.의존명사, Tag.일반명사}), forms({"년", "세기", "월", "일", "시", "분", "초"}))
    .tag_form(Tag.명사파생접미사, "경").if_spaced()
    .msg("'{dform[0]}{form[0]}경'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_경_3_붙여쓰기")
    .tag(Tag.일련번호)
    .tag_form(Tag.명사파생접미사, "경").if_spaced()
    .msg("'{dform[0]}경'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_날짜_부_붙여쓰기")
    .tag(Tag.숫자)
    .AND(tags({Tag.의존명사, Tag.일반명사}), forms({"년", "세기", "월", "일", "시", "분", "초"}))
    .tag_form(Tag.명사파생접미사, "부").if_spaced()
    .msg("'{dform[0]}{form[0]}부'로 붙여 써야 합니다.").build(),

    *rule().id("XSN_권_붙여쓰기")
    .tag(Tag.숫자)
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("위"))
    .tag_form(Tag.명사파생접미사, "권").if_spaced()
    .msg("'{dform[0]}위권'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_권_2_붙여쓰기")
    .tag_form(Tag.일반명사, "상위")
    .tag_form(Tag.명사파생접미사, "권").if_spaced()
    .msg("'{form[0]}권'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_꼴_붙여쓰기")
    .tag(Tag.숫자)
    .AND(tag(Tag.의존명사), forms(단위의존명사_FORMS))
    .form("꼴").if_spaced()
    .msg("'{dform[0]}{form[0]}꼴'로 붙여 써야 합니다.").build(),

    *rule().id("XSN_끼리_붙여쓰기")
    .tags({Tag.일반명사, Tag.명사파생접미사, Tag.대명사})
    .tag_form(Tag.명사파생접미사, "끼리").if_spaced()
    .msg("'끼리'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_별_붙여쓰기")
    .any()
    .tag_form(Tag.명사파생접미사, "별").if_spaced()
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'별'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_화_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사})
    .tag_form(Tag.명사파생접미사, "화").if_spaced()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'화'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_화_2_붙여쓰기")
    .AND(tags({Tag.일반명사, Tag.고유명사}), NOT(form("해당")))
    .tag_form(Tag.명사파생접미사, "화").if_spaced()
    .tags({Tag.부사격조사, Tag.목적격조사}).context()
    .msg("'화'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_상_붙여쓰기")
    .any()
    .tag_form(Tag.명사파생접미사, "상").if_spaced()
    .msg("위치 관계를 나타낼 경우 '네트워크상에'와 같이 붙여 써야 합니다.").build(),

    *rule().id("XSN_상_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(상_MUST_ATTACHED))
    .tag_form(Tag.일반명사, "상").if_spaced()
    .msg("'{form[0]}상'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_하_붙여쓰기")
    .tags(TagGroup.체언)
    .tag_form(Tag.일반명사, "하").if_spaced()
    .AND(tag(Tag.부사격조사), forms({"에", "에서"})).context()
    .msg("'~의 아래'의 의미라면, '{dform[0]}하'로 붙여 써야 합니다. (예시: 그렇다는 전제하에)").build(),
    
    *rule().id("XSN_하_2_붙여쓰기")
    .tags(TagGroup.체언)
    .tag_form(Tag.일반명사, "하").if_spaced()
    .tag(Tag.관형격조사).context()
    .msg("'~의 아래'의 의미라면, '{dform[0]}하'로 붙여 써야 합니다. (예시: 그렇다는 전제하에)").build(),

    *rule().id("XSN_분_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(분_MUST_ATTACHED_NOUNS))
    .tag_form(Tag.의존명사, "분").if_spaced()
    .msg("'{form[0]}분'으로 붙여 써야 합니다.")
    .detail("이때의 '분'은 앞 말과 붙여 높임의 의미를 나타내는 접사입니다. 따라서 없어도 문장이 성립한다면 붙여 써야 하고, 없을 때 문장이 성립하지 않으면 의존명사이므로 띄어 써야 합니다.\n(접사인 경우) 남편분이 직접 와 주세요. / 남편__이 직접 와 주세요.\n(의존명사인 경우) 많은 분들이 모여 주셨습니다. / 많은 __들이 모여 주셨습니다.").build(),

    *rule().id("XSN_분_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(분_MAY_ATTACHED_NOUNS))
    .tag_form(Tag.의존명사, "분").if_spaced()
    .tag(Tag.주격조사).context()
    .msg("'{form[0]}분'으로 붙여 써야 합니다.")
    .detail("이때의 '분'은 앞 말과 붙여 높임의 의미를 나타내는 접사입니다. 따라서 없어도 문장이 성립한다면 붙여 써야 하고, 없을 때 문장이 성립하지 않으면 의존명사이므로 띄어 써야 합니다.\n(접사인 경우) 남편분이 직접 와 주세요. / 남편__이 직접 와 주세요.\n(의존명사인 경우) 많은 분들이 모여 주셨습니다. / 많은 __들이 모여 주셨습니다.").build(),

    *rule().id("XSN_계_붙여쓰기")
    .any()
    .tag_form(Tag.명사파생접미사, "계").if_spaced()
    .msg("분야/영역의 의미인 경우, '계'를 앞 말과 붙여 써야 합니다. (예시: 연예계)").build(),
    
    *rule().id("XSN_비_붙여쓰기")
    .forms({"아르바이트", "회", "알바"})
    .form("비").if_spaced()
    .msg("'비용'의 뜻인 경우, '{form[0]}비'로 붙여 씁니다.").build(),
    
    *rule().id("XSN_차_붙여쓰기")
    .forms({"확인", "휴식", "관광", "격려", "연구", "답례", "응원"})
    .form("차").if_spaced()
    .msg("'{form[0]}차'로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_어치_붙여쓰기")
    .any()
    .form("어치").if_spaced()
    .msg("'만 원어치'처럼 '어치'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_짜리_붙여쓰기")
    .any()
    .form("짜리").if_spaced()
    .msg("'만 원짜리'처럼 '짜리'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_투성이_붙여쓰기")
    .any()
    .form("투성이").if_spaced()
    .msg("'투성이'를 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_투성이_2_붙여쓰기")
    .any()
    .tag_form(Tag.일반명사, "투").if_spaced()
    .tag_form(Tag.명사파생접미사, "성")
    .AND(tag(Tag.긍정지정사), length(1))
    .msg("'투성이'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_순_붙여쓰기")
    .tags({Tag.알파벳, Tag.일반명사, Tag.숫자})
    .tag(Tag.닫는부호).opt()
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("순")).if_spaced()
    .msg("순서를 나타낼 경우 '날짜순으로'와 같이 붙여 써야 합니다.").build(),

    *rule().id("XSN_순_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"알파벳", "신장", "키", "몸무게"}))
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("순")).if_spaced()
    .msg("순서를 나타낼 경우 '날짜순으로'와 같이 붙여 써야 합니다.").build(),

        *rule().id("XSN_순_붙여쓰기_SUP").sup(2)
        .tags({Tag.구분부호, Tag.닫는부호, Tag.기타특수문자, Tag.붙임표}).context()
        .tags({Tag.알파벳, Tag.일반명사, Tag.숫자}).opt().context()
        .tags({Tag.알파벳, Tag.일반명사, Tag.숫자})
        .tag(Tag.닫는부호).opt()
        .AND(tags({Tag.일반명사, Tag.의존명사}), form("순")).if_spaced().build(),
        
        *rule().id("XSN_순_붙여쓰기_SUP_2").sup(2)
        .tags({Tag.기타특수문자, Tag.붙임표}).context()
        .tags({Tag.알파벳, Tag.일반명사, Tag.숫자})
        .tag(Tag.닫는부호).opt()
        .AND(tags({Tag.일반명사, Tag.의존명사}), form("순")).if_spaced().build(),

    *rule().id("XSN_씩_붙여쓰기")
    .any()
    .tag_form(Tag.명사파생접미사, "씩").if_spaced()
    .msg("'씩'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_가량_붙여쓰기")
    .tag(Tag.관형사).context()
    .forms(날짜_의존명사_FORMS)
    .form("가량").if_spaced()
    .msg("'가량'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_가량_2_붙여쓰기")
    .OR(tag_form(Tag.기타특수문자, "%"), tag_form(Tag.의존명사, "퍼센트"))
    .form("가량").if_spaced()
    .msg("'가량'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_가량_3_붙여쓰기")
    .tag(Tag.숫자).context()
    .AND(tag(Tag.알파벳), forms({"m", "km", "cm", "mm", "M", "KM", "CM", "MM"}))
    .form("가량").if_spaced()
    .msg("'가량'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_가량_4_붙여쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.의존명사)
    .form("가량").if_spaced()
    .msg("'가량'을 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_전_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"아이템"})).context()
    .tag_form(Tag.명사파생접미사, "전").if_spaced()
    .msg("'{form[0]}전'으로 붙여 써야 합니다.")
    .detail("'전투' 또는 '전쟁'을 뜻하는 '전'은 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_전_2_붙여쓰기")
    .AND(tag(Tag.일반명사), forms({"아이템"})).context()
    .tag_form(Tag.고유명사, "전만").if_spaced()
    .msg("'{form[0]}전'으로 붙여 써야 합니다.")
    .detail("'전투' 또는 '전쟁'을 뜻하는 '전'은 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_대_붙여쓰기")
    .AND(tag(Tag.수사), forms(MONEY_DETERMINERS | {"수천억", "억"}))
    .tag_form(Tag.명사파생접미사, "대").if_spaced()
    .msg("'{dform[0]}대'로 붙여 써야 합니다.").build(),

    *rule().id("XSN_대_2_붙여쓰기")
    .tag_form(Tag.일반명사, "동").context()
    .tags({Tag.일반명사, Tag.알파벳})
    .tag_form(Tag.일반명사, "대").if_spaced()
    .msg("'{dform[0]}대'로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_대_3_붙여쓰기")
    .tag_form(Tag.관형사, "몇").context()
    .tag(Tag.수사).context()
    .tag(Tag.수사).context().opt()
    .tag(Tag.의존명사).context()
    .tag_form(Tag.의존명사, "대").if_spaced()
    .msg("'대'를 앞 말과 붙여 써야 합니다.").build(), 

    *rule().id("XSN_대_4_붙여쓰기")
    .tag(Tag.숫자).context()
    .forms({"십", "백", "천", "만", "억"}).context().opt()
    .tag_form(Tag.의존명사, "번")
    .form("대").if_spaced()
    .tags({Tag.긍정지정사, Tag.선어말어미, Tag.종결어미}).context()
    .msg("'대'를 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("XSN_직_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(직_MUST_ATTACHED_NOUNS))
    .tag_form(Tag.일반명사, "직").if_spaced()
    .msg("'{form[0]}직'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_적_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.명사파생접미사, "적").if_spaced()
    .tag(Tag.긍정지정사).context()
    .msg("'{dform[0]}적'으로 붙여 써야 합니다.").build(),

        *rule().id("XSN_적_붙여쓰기_SUPPRESS").sup_all()
        .AND(tag(Tag.일반명사), form("계열")).context()
        .tag_form(Tag.명사파생접미사, "적").if_spaced()
        .tag(Tag.긍정지정사).context()
        .msg("'{dform[0]}적'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_적_2_붙여쓰기")
    .tags({Tag.일반명사, Tag.알파벳})
    .tag_form(Tag.명사파생접미사, "적").if_spaced()
    .form("내용").context()
    .msg("'{dform[0]}적'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_시_붙여쓰기")
    .tag(Tag.어근)
    .tag_form(Tag.명사파생접미사, "시").if_spaced()
    .tag_form(Tag.동사파생접미사, "되").context()
    .msg("'{dform[0]}시'로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_급_붙여쓰기")
    .tag(Tag.숫자)
    .tag(Tag.알파벳)
    .tag_form(Tag.일반명사, "급").if_spaced()
    .msg("'{dform[0]}{dform[1]}급'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_당_붙여쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.의존명사)
    .tag_form(Tag.명사파생접미사, "당").if_spaced()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.숫자).context()
    .msg("'{dform[0]}당'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_당_2_붙여쓰기")
    .tag(Tag.숫자).context()
    .forms({"대미지"})
    .tag_form(Tag.일반명사, "당").if_spaced()
    .msg("'{form[0]}당'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_당_3_붙여쓰기")
    .tag(Tag.숫자).context()
    .tag(Tag.의존명사)
    .tag_form(Tag.일반명사, "당").if_spaced()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.숫자).context()
    .msg("'{dform[0]}당'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_당_4_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "당").if_spaced()
    .tag(Tag.숫자).context()
    .forms(단위의존명사_FORMS | 단위일반명사_FORMS).context()
    .msg("'{dform[0]}당'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_생_붙여쓰기")
    .tag(Tag.숫자).context()
    .tag_form(Tag.의존명사, "월").context()
    .tag(Tag.숫자)
    .tag_form(Tag.의존명사, "일")
    .tag_form(Tag.일반명사, "생").if_spaced()
    .msg("'{dform[0]}일생'으로 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_생_2_붙여쓰기")
    .tag(Tag.숫자)
    .tag_form(Tag.의존명사, "년").context()
    .AND(tags({Tag.일반명사, Tag.명사파생접미사}), form("생")).if_spaced()
    .msg("'{dform[0]}년생'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_풍_붙여쓰기")
    .forms({"동양", "서양", "동양식", "서양식"}).context()
    .tag(Tag.일반명사)
    .tag_form(Tag.일반명사, "풍").if_spaced()
    .msg("'풍'을 앞 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XSN_복_붙여쓰기")
    .tag_form(Tag.일반명사, "트레이닝")
    .tag_form(Tag.일반명사, "복").if_spaced()
    .msg("'{form[0]}복'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_간_붙여쓰기")
    .tag(Tag.숫자)
    .AND(tag(Tag.의존명사), forms(날짜_의존명사_FORMS)).if_not_spaced()
    .AND(tags({Tag.일반명사, Tag.의존명사}), form("간")).if_spaced()
    .msg("'{dform[0]}{form[0]}간'으로 붙여 써야 합니다.").build(),

    *rule().id("XSN_털이_띄어쓰기")
    .tag_form(Tag.일반명사, "빈집")
    .tag_form(Tag.명사파생접미사, "털이").if_not_spaced()
    .msg("'빈집 털이'로 띄어 써야 합니다.").build(),
]

_XSV = [
    *rule().id("XSV_하다_붙여쓰기")
    .tags({Tag.일반명사, Tag.고유명사, Tag.어근})
    .tag(Tag.명사파생접미사).if_not_spaced()
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'{dform[0]}{dform[1]}하다'로 붙여 써야 합니다.").build(),

        *rule().id("XSV_하다_붙여쓰기_SUPRESS").sup_all()
        .tags({Tag.일반명사, Tag.고유명사})
        .AND(tag(Tag.명사파생접미사), forms({"상", "끼리", "쯤", "씩", "들", "님"})).if_not_spaced()
        .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
        .build(),
    
    *rule().id("XSV_OO시하다_붙여쓰기")
    .tag(Tag.어근)
    .tag_form(Tag.명사파생접미사, "시")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).if_spaced()
    .msg("'{dform[0]}시하다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_되다_붙여쓰기")
    .NOT(tag(Tag.관형사형전성어미)).context()
    .AND(tag(Tag.일반명사), forms(되다_MUST_ATTACHED))
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'{form[0]}되다'로 붙여 써야 합니다.").build(),

        *rule().id("XSV_되다_붙여쓰기_SUP").sup_all()
        .forms({"아무", "아무런"}).context()
        .form("문제")
        .tag_form(Tag.동사, "되").if_spaced().build(),

    *rule().id("XSV_되다_일반부사_붙여쓰기")
    .AND(tag(Tag.일반부사), forms({"흐지부지"}))
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'{form[0]}되다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_받다_붙여쓰기")
    .NOT(tags({Tag.관형사형전성어미, Tag.일반명사})).context()
    .AND(tag(Tag.일반명사), forms(받다_MUST_ATTACHED))
    .tag_form(Tag.동사불규칙활용, "받").if_spaced()
    .msg("'{dform[0]}받다'로 붙여 써야 합니다.").detail("물리적으로 전달받는 것이 아닌, 어떤 행위의 대상이 됨을 나타낼 때에는 '받다'를 앞 말과 붙여 써야 합니다.\n예를 들어 '평가받다'의 경우, '평가'라는 물건을 받는 것이 아닌 '평가를 당하다'의 의미이므로 '평가받다'로 붙여 씁니다.\n'받다'를 '하다'로 바꿔 써서 말이 된다면, 붙여 씁니다.\n※열받다는 예외적으로 붙여 씁니다.").build(),
    
    *rule().id("XSV_취급받다_붙여쓰기")
    .tag_form(Tag.부사격조사, "로").context()
    .tag_form(Tag.일반명사, "취급")
    .tag_form(Tag.동사불규칙활용, "받").if_spaced()
    .msg("'취급받다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_어지다_붙여쓰기")
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.형용사, Tag.형용사불규칙활용, Tag.형용사규칙활용, Tag.형용사파생접미사, Tag.형용사파생접미사규칙활용, Tag.형용사파생접미사불규칙활용})
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지").if_spaced()
    .any().context()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"어\", \"연결어미\"), (\"지\", \"보조용언\"), (\"다\", \"종결어미\"))'로 붙여 써야 합니다.").build(),
    
        *rule().id("XSV_어지다_붙여쓰기_SUP").sup(2)
        .tag(Tag.연결어미).context()
        .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.형용사, Tag.형용사불규칙활용, Tag.형용사규칙활용, Tag.형용사파생접미사, Tag.형용사파생접미사규칙활용, Tag.형용사파생접미사불규칙활용})
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.보조용언, "지").if_spaced()
        .any().if_not_spaced().context().build(),
        
        *rule().id("XSV_어지다_붙여쓰기_SUP_2").sup(2)
        .tag_form(Tag.동사, "튀")
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.보조용언, "지").if_spaced()
        .any().if_not_spaced().context().build(),

        *rule().id("XSV_어지다_붙여쓰기_SUP_3").sup(2)
        .tag_form(Tag.동사, "찾")
        .tag_form(Tag.연결어미, "어")
        .tag_form(Tag.보조용언, "지").if_spaced() # 찾아 지었다 (짓다) 같은 경우 오탐
        .any().if_not_spaced().context().build(),
    
    *rule().id("XSV_시키다_붙여쓰기")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "시키").if_spaced()
    .msg("'{dform[0]}시키다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_시키다_동사_붙여쓰기")
    .AND(tag(Tag.일반명사), forms(시키다_NOUNS_MUST_ATTACHED))
    .tag_form(Tag.동사, "시키").if_spaced()
    .msg("'{form[0]}시키다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_거리다_붙여쓰기")
    .any()
    .tag_form(Tag.동사파생접미사, "거리").if_spaced()
    .msg("'{dform[0]}거리다'로 붙여 써야 합니다.").build(),
    
    *rule().id("XSV_거리다_2_붙여쓰기")
    .tags({Tag.일반명사, Tag.어근})
    .tag_form(Tag.동사, "거리").if_spaced()
    .msg("'{dform[0]}거리다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_거리다_3_붙여쓰기")
    .AND(tag(Tag.일반부사), NOT(forms({"두근두근", "중얼중얼", "바들바들"})))
    .tag_form(Tag.동사, "거리").if_spaced()
    .msg("'{dform[0]}거리다'로 붙여 써야 합니다.").build(),

    *rule().id("XSV_드리다_붙여쓰기")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.일반명사, "감사")
    .tag_form(Tag.동사, "드리").if_spaced()
    .msg("'{form[1]}드리다'로 붙여 써야 합니다.").build(),
]

_XPN = [
    *rule().id("XPN_제_숫자_붙여쓰기")
    .tag_form(Tag.체언접두사, "제")
    .AND(tags({Tag.숫자, Tag.수사}), NOT(forms({"이"}))).if_spaced()
    .AND(NOT(tags({Tag.긍정지정사, Tag.알파벳, Tag.여는부호})), NOT(form("년"))).context()
    .msg("순서를 나타낼 때는 '제1회'와 같이 숫자를 앞 말과 붙여 써야 합니다.").build(),
    
        *rule().id("XPN_제_숫자_붙여쓰기_SUP").sup(2)
        .tag_form(Tag.관형사, "이").context()
        .tag_form(Tag.체언접두사, "제").if_not_spaced()
        .AND(tags({Tag.숫자, Tag.수사}), NOT(forms({"이"}))).if_spaced()
        .AND(NOT(tags({Tag.긍정지정사, Tag.알파벳, Tag.여는부호})), NOT(form("년"))).context().build(),
            
    *rule().id("XPN_초_붙여쓰기")
    .NOT(tag(Tag.숫자)).context()
    .tag_form(Tag.체언접두사, "초")
    .NOT(form("단위")).if_spaced()
    .msg("'초(超)-'는 접두사이므로 뒤에 오는 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XPN_폐_붙여쓰기")
    .tag_form(Tag.체언접두사, "폐")
    .any().if_spaced()
    .msg("'폐(廃)-'는 접두사이므로 뒤에 오는 말과 붙여 써야 합니다.").build(),
    
    *rule().id("XPN_비_붙여쓰기")
    .tag_form(Tag.체언접두사, "비")
    .tag(Tag.일반명사).if_spaced()
    .tag_form(Tag.명사파생접미사, "적")
    .msg("'비{dform[1]}적'으로 붙여 써야 합니다.").build(),

    *rule().id("XPN_재_붙여쓰기")
    .tag_form(Tag.체언접두사, "재")
    .tag(Tag.일반명사).if_spaced()
    .msg("'재{dform[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
    
    *rule().id("XPN_최_붙여쓰기")
    .tag_form(Tag.체언접두사, "최")
    .forms({"약체"}).if_spaced()
    .msg("'최{form[1]}'batchim(\"으로\", \"로\") 붙여 써야 합니다.").build(),
]

_XR = [
    *rule().id("XR_일반부사 뒤_어근+형용사파생접미사_띄어쓰기")
    .tag(Tag.일반부사)
    .tag(Tag.어근).if_not_spaced()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .msg("'{dform[1]}하다'를 앞 말과 띄어 써야 합니다.").build(),
]

_IC = [
    *rule().id("IC_아참_띄어쓰기")
    .tag_form(Tag.감탄사, "아참")
    .msg("'아 참'으로 띄어 써야 합니다.").build(),
    
    *rule().id("IC_거참_붙여쓰기")
    .tag_form(Tag.감탄사, "거")
    .tag_form(Tag.감탄사, "참").if_spaced()
    .msg("'거참'으로 붙여 써야 합니다.").build(),
    
    *rule().id("IC_그것참_붙여쓰기")
    .AND(tag(Tag.대명사), forms({"그것", "그거"}))
    .tag_form(Tag.일반부사, "참").if_spaced()
    .msg("'{form[0]}참'으로 붙여 써야 합니다.").build(),
]

_SE = [
    # *rule()
    # .id("SE_뒤_띄어쓰기")
    # .any().context()
    # .tag(Tag.줄임표).if_not_spaced()
    # .tag(Tag.대명사).if_not_spaced()
    # .msg("말줄임표 뒤에 띄어쓰기가 없는 것 같습니다.").build(),
]

_IDIOM = [
    *rule().id("IDIOM_듣도 보도 못하다_붙여쓰기")
    .tag_form(Tag.동사규칙활용, "듣")
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.동사, "보")
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'듣도 보도 못하다'로 붙여 써야 합니다.").build(),

    *rule().id("IDIOM_듣도 보도 못하다_2_붙여쓰기")
    .tag_form(Tag.동사규칙활용, "듣")
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.동사, "보").if_not_spaced()
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.보조용언, "못하").if_spaced()
    .msg("'듣도 보도 못하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("IDIOM_빼도 박도 못하다_붙여쓰기")
    .tag_form(Tag.동사, "빼")
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.동사, "박")
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.일반부사, "못")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하")).if_spaced()
    .msg("'빼도 박도 못하다'로 붙여 써야 합니다.").build(),

    *rule().id("IDIOM_빼도 박도 못하다_2_붙여쓰기")
    .tag_form(Tag.동사, "빼")
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.동사, "박").if_not_spaced()
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.보조용언, "못하").if_spaced()
    .msg("'빼도 박도 못하다'로 띄어 써야 합니다.").build(),

    *rule().id("IDIOM_~지 못하다_붙여쓰기")
    .tag_form(Tag.연결어미, "지").context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.일반부사, "못")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'~지 못하다'로 붙여 써야 합니다.").build(),

    *rule().id("IDIOM_잘 안되다_붙여쓰기")
    .tag_form(Tag.일반부사, "잘").context()
    .tag_form(Tag.보조사, "은").opt().context()
    .tag_form(Tag.일반부사, "안")
    .tag_form(Tag.동사, "되").if_spaced()
    .msg("'잘 안되다'로 붙여 써야 합니다.")
    .detail("띄어쓰기 간소화 차원에서 '잘 (OO가) 안되다'는 무조건 '안되다'로 붙여 쓰는 것으로 통일되었습니다.").build(),

    *rule().id("IDIOM_왔다 갔다 하다_띄어쓰기")
    .tag_form(Tag.동사, "오")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "가")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'왔다 갔다 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("IDIOM_왔다 갔다 하다_2_띄어쓰기")
    .tag_form(Tag.동사, "오")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "가").if_not_spaced()
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "하").if_spaced()
    .msg("'왔다 갔다 하다'로 띄어 써야 합니다.").build(),
    
    *rule().id("IDIOM_왔다 갔다 하다_3_띄어쓰기")
    .tag_form(Tag.일반부사, "왔다갔다")
    .tag_form(Tag.동사, "하")
    .msg("'왔다 갔다 하다'로 띄어 써야 합니다.").build(),

    *rule().id("IDIOM_하나 마나 하다_띄어쓰기")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.연결어미, "나").context()
    .tag_form(Tag.동사, "말").context()
    .tag_form(Tag.연결어미, "나")
    .tag_form(Tag.동사, "하").if_not_spaced()
    .msg("'하다'를 앞 말과 띄어 써야 합니다.").build(),
]

_WORD_3 = [
    *word_3("기분", Tag.일반명사, "전환", Tag.일반명사, "하", Tag.동사파생접미사, spacing_rule=SpacingRule.SPACED, message="기분 전환 하다"),
    *word_3("기분", Tag.일반명사, "전환", Tag.일반명사, "하", Tag.동사, spacing_rule=SpacingRule.SPACED, message="기분 전환 하다"),
    *word_3("특별", Tag.어근, "취급", Tag.일반명사, "하", Tag.동사파생접미사, spacing_rule=SpacingRule.SPACED, message="특별 취급 하다"),
    *word_3("특별", Tag.일반명사, "대우", Tag.일반명사, "하", Tag.동사파생접미사, spacing_rule=SpacingRule.SPACED, message="특별 대우 하다"),
    *word_3("근력", Tag.일반명사, "운동", Tag.일반명사, "하", Tag.동사파생접미사, spacing_rule=SpacingRule.SPACED, message="근력 운동 하다"),
    
    *word_3("인종", Tag.일반명사, "차별", Tag.일반명사, "주의자", Tag.일반명사, spacing_rule=SpacingRule.ATTACHED, message="인종차별주의자"),
]

_LOANWORDS = [
    *rule().id("LW_노하우_붙여쓰기")
    .form("노")
    .form("하우").if_spaced()
    .msg("'노하우'로 붙여 써야 합니다.").build(),
    
    *rule().id("LW_헤어스타일_붙여쓰기")
    .tag_form(Tag.일반명사, "헤어")
    .tag_form(Tag.일반명사, "스타일").if_spaced()
    .msg("'헤어스타일'로 붙여 써야 합니다.").build(),
    
    *rule().id("LW_포비아_붙여쓰기")
    .tags({Tag.고유명사, Tag.일반명사})
    .tag_form(Tag.고유명사, "포비아").if_spaced()
    .msg("'-phobia'는 접미사이므로, 앞 말과 붙여 써야 합니다.").build(),

    *rule().id("LW_트레이드마크_붙여쓰기")
    .tag_form(Tag.일반명사, "트레이드")
    .tag_form(Tag.일반명사, "마크").if_spaced()
    .msg("'트레이드마크'로 붙여 써야 합니다.").build(),

    *rule().id("LW_카운트다운_붙여쓰기")
    .tag_form(Tag.일반명사, "카운트")
    .tag_form(Tag.일반명사, "다운").if_spaced()
    .msg("'카운트다운'으로 붙여 써야 합니다.").build(),
    
    *rule().id("LW_톱클래스_붙여쓰기")
    .tag_form(Tag.일반명사, "톱")
    .tag_form(Tag.일반명사, "클래스").if_spaced()
    .msg("'톱클래스'로 붙여 써야 합니다.").build(),
    
    *rule().id("LW_클로즈업_붙여쓰기")
    .tag_form(Tag.일반명사, "클로즈")
    .tag_form(Tag.일반명사, "업").if_spaced()
    .msg("'클로즈업'으로 붙여 써야 합니다.").build(),

    *rule().id("LW_벤치마킹_붙여쓰기")
    .tag_form(Tag.일반명사, "벤치")
    .tag_form(Tag.일반명사, "마킹").if_spaced()
    .msg("'벤치마킹'으로 붙여 써야 합니다.").build(),

    *rule().id("LW_마지노선_붙여쓰기") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "마지노")
    .tag_form(Tag.일반명사, "선")
    .msg("'마지노선'으로 붙여 써야 합니다.").build(),

    *rule().id("LW_커튼콜_붙여쓰기")
    .tag_form(Tag.일반명사, "커튼")
    .tag_form(Tag.일반명사, "콜").if_spaced()
    .msg("'커튼콜'로 붙여 써야 합니다.").build(),

    *rule().id("LW_커트라인_붙여쓰기")
    .form("커트")
    .tag_form(Tag.일반명사, "라인").if_spaced()
    .msg("'합격선', '한계선'의 의미인 경우, '커트라인'으로 붙여 써야 합니다.").build(),
]

_SENTENCE = [
    *rule().id("SENTENCE_종결부호 뒤_체언_띄어쓰기")
    .tag(Tag.종결어미).context()
    .tag_form(Tag.종결부호, ".")
    .AND(tags({Tag.일반명사, Tag.대명사}), NOT(form("​"))).if_not_spaced()
    .msg("마침표 뒤에 띄어쓰기가 없습니다.").build(),
    
    *rule().id("SENTENCE_종결부호 뒤_접속부사_띄어쓰기")
    .tag(Tag.종결어미).context()
    .tag_form(Tag.종결부호, ".")
    .tag(Tag.접속부사).if_not_spaced()
    .msg("마침표 뒤에 띄어쓰기가 없습니다.").build(),
    
    *rule().id("SENTENCE_종결부호 뒤_일반부사_띄어쓰기")
    .tag(Tag.종결어미).context()
    .tag_form(Tag.종결부호, ".")
    .tag(Tag.일반부사).if_not_spaced()
    .msg("마침표 뒤에 띄어쓰기가 없습니다.").build(),
    
    *rule().id("SENTENCE_관형사형전성어미_일반명사_종결부호 뒤_체언_띄어쓰기")
    .tag(Tag.관형사형전성어미).context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.종결부호, ".")
    .tags({Tag.일반명사, Tag.대명사}).if_not_spaced()
    .msg("마침표 뒤에 띄어쓰기가 없습니다.").build(),
    
    *rule().id("SENTENCE_연결어미_쉼표_숫자_의존명사")
    .tag(Tag.연결어미)
    .tag_form(Tag.구분부호, ",")
    .tag(Tag.숫자).if_not_spaced()
    .tag(Tag.의존명사).context()
    .msg("마침표 뒤에 띄어쓰기가 없습니다.").build(),

    *rule().id("SENTENCE_마침표 앞 띄어쓰기")
    .tag(Tag.종결어미).if_not_spaced()
    .tag_form(Tag.종결부호, ".").if_spaced()
    .tag(Tag.일반명사).context()
    .msg("마침표 앞에 불필요한 띄어쓰기가 있는 것 같습니다.").build(),
]

def rule() -> RuleBuilder:
    return RuleBuilder(SpellErrorType.NEED_ML_JUDGE)

_NEED_ML_JUDGE = [
    *rule().id("열받다_띄어쓰기")
    .tag_form(Tag.일반명사, "열")
    .tag_form(Tag.동사불규칙활용, "받").if_spaced()
    .msg("'화나다'의 의미일 경우 '열받다'로 붙여 써야 합니다.").build(),
    
    # 오늘따라 운이 좋네.	오늘 따라 운이 좋네.
    *rule().id("따라_붙여쓰기")
    .tag_form(Tag.동사, "따르").if_spaced()
    .tag_form(Tag.연결어미, "어")
    .msg("'따라'를 앞 말과 붙여 써야 합니다.").build(),    
    
    *rule().id("저세상_붙여쓰기")
    .tag_form(Tag.관형사, "저")
    .tag_form(Tag.일반명사, "세상").if_spaced()
    .msg("'저승'의 의미일 경우 '저세상'으로 붙여 써야 합니다.").build(),
    
    *rule().id("자기주장_붙여쓰기")
    .form("자기")
    .tag_form(Tag.일반명사, "주장").if_spaced()
    .msg("'자기주장'으로 붙여 써야 합니다.").build(),
    
    *rule().id("다하다_붙여쓰기")
    .tag_form(Tag.일반부사, "다")
    .tag_form(Tag.동사파생접미사, "하").if_spaced()
    .msg("'다하다'로 붙여 써야 합니다.").build(),
    
    *rule().id("그럴듯하다_붙여쓰기")
    .tag_form(Tag.형용사규칙활용, "그렇")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "듯").if_spaced()
    .msg("'제법 그렇다', '제법 괜찮다'의 의미인 경우 '그럴듯하다'로 붙여 써야 합니다.").build(),

    *rule().id("지켜보다_붙여쓰기")
    .tag_form(Tag.동사, "지키")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "보").if_spaced()
    .msg("'주의깊게 보다'인 경우에는 '지켜보다'로 붙여 써야 합니다.")
    .build(),

    *rule().id("흘러들어 오다_띄어쓰기")
    .tag_form(Tag.동사, "흐르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "들어오").if_not_spaced()
    .msg("'흘러들어 오다'로 띄어 써야 합니다.").build(),
]

SPACING_ERRORS = [
    *_SPACING_ERRORS,
    *_NNB,
    *_NNG,
    *_NNG_SINGLE_WORDS,
    *_NNG_NNG,
    *_NP,
    *_NR,
    *_VERBS,
    *_VV,
    *_MAG_VV,
    *_NNG_VV,
    *_VV_EC_VV,
    *_VX,
    *_VA,
    *_NNG_VA,
    *_VCP,
    *_VCN,
    *_MM,
    *_MAG,
    *_MAJ,
    *_JC,
    *_JX,
    *_JKB,
    *_JKC,
    *_JKS,
    *_JKO,
    *_JKQ,
    *_EF,
    *_EC,
    *_EP,
    *_ETN,
    *_ETM,
    *_SN,
    *_SS,
    *_XSA,
    *_XSN,
    *_XSV,
    *_XPN,
    *_XR,
    *_IC,
    *_SE,
    *_IDIOM,
    *_WORD_3,
    *_LOANWORDS,
    *_SENTENCE,
]