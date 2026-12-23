from src.engines.configs.rule_builder import RuleBuilder, AND, OR, NOT, tag, tags, tag_form, form, forms, lemma, batchim, no_batchim, any_batchim, longer, length, SpacingRule, KoSpellRules
from src.engines.configs.rule_helper import abbr_vowel_ending_connectives, 로서_combinations, 으로서_combinations, nng_컨대
from src.engines.configs.rule_constants import 모음연결어미_FORMS, ㄹ사용불가_연결어미_FORMS, JOSA_TARGETS, 피우다_TARGETS, 펴다_TARGETS, 색상_ADJ_FORMS, 색상_NOUNS, 켜다_TARGETS, 띠다_TARGETS, 단위의존명사_FORMS, 단위일반명사_FORMS, 맞히다_TARGETS, 부치다_TARGETS, 째_TARGETS
from src.models.interface import Tag, TagGroup, SpellErrorType

def rule() -> RuleBuilder:
    return RuleBuilder(SpellErrorType.SPELLING)

_CERTAINS: list[KoSpellRules] = [
    *rule()
    .tag_form(Tag.동사, "있")
    .tag_form(Tag.선어말어미, "엇")
    .msg("'있었다'의 오타입니다.")
    .build(),

    *rule()
    .tag_form(Tag.일반명사, "머리")
    .tag_form(Tag.일반명사, "속")
    .msg("'머릿속'이 올바른 표현입니다.")
    .build(),

    *rule()
    .tag_form(Tag.보조용언, "계시")
    .tag_form(Tag.종결어미, "군")
    .msg("'계시는군'의 형태로 써야 합니다.")
    .build(),

    *rule()
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.관형격조사, "의")
    .msg("조사 '의'가 중복으로 사용된 것 같습니다.")
    .build(),
    
    *rule()
    .OR(tag_form(Tag.동사, "하"), tag_form(Tag.동사파생접미사, "하")).context()
    .OR(tag_form(Tag.선어말어미, "었"), tag_form(Tag.선어말어미, "겠")).context()
    .tag_form(Tag.동사, "쓰")
    .AND(tag(Tag.종결어미), forms({"ᆸ니다", "ᆸ니까"}))
    .msg("'습니다'의 오타가 아닌가요?")
    .build(),
    
    *rule()
    .tag_form(Tag.보조용언, "있")
    .tag_form(Tag.선어말어미, "엇")
    .msg("'있었'의 오타가 아닌가요?")
    .build(),
    
    *rule()
    .tag_form(Tag.보조용언, "않")
    .tag_form(Tag.동사, "되")
    .msg("'안 돼'의 오타가 아닌가요?")
    .build(),
    
    *rule()
    .AND(tag(Tag.일반명사), forms({"재미", "상관", "관심", "흥미"}))
    .form("잇")
    .msg("'있다'의 오타가 아닌가요?")
    .build(),
    
    *rule()
    .tag_form(Tag.동사, "간지르")
    .msg("'간질이다'가 올바른 표현입니다. 예: 간질임, 간질이다 등")
    .build(),
    
    *rule()
    .tag_form(Tag.일반부사, "웬지")
    .msg("'왠지'가 올바른 표현입니다.")
    .build(),
    
    *rule()
    .tag_form(Tag.일반부사, "어따")
    .tag_form(Tag.동사, "대")
    .tag_form(Tag.연결어미, "고")
    .msg("'얻다 대고'가 올바른 표현입니다.")
    .build(),

    *rule()
    .tag_form(Tag.동사, "떼우")
    .msg("'때우다'의 오타가 아닌가요?")
    .build(),
    
    *rule().id("OM_명사+습니다")
    .tag(Tag.일반명사)
    .tag_form(Tag.종결어미, "습니다")
    .msg("'습니다' 앞에 '했', 또는 '됐'이 누락되지 않았나요?")
    .build(),

    *rule()
    .id("MIF_쓰라는")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.연결어미, "어")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.연결어미, "라는")
    .msg("'쓰라는'이 올바른 표현입니다.").build(),

    *rule()
    .id("MIF_쓰라고")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.종결어미, "어")
    .tag_form(Tag.인용격조사, "라고")
    .msg("'쓰라고'가 올바른 표현입니다.").build(),
]

_OM = [
    *rule().id("OM_뿜어 나오다")
    .tag_form(Tag.동사, "뿜")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "나오")
    .msg("'뿜어져 나오다'로 써야 합니다.").build(),

    *rule().id("OM_안절부절못하다")
    .tag_form(Tag.일반부사, "안절부절")
    .tag_form(Tag.동사, "하")
    .msg("'안절부절못하다'가 올바른 표현입니다.").build(),

    *rule().id("OM_가능한 한")
    .tag_form(Tag.일반명사, "가능")
    .tag_form(Tag.형용사파생접미사, "하")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tag(Tag.일반부사), NOT(forms({"이른바", "거의", "상당히"})))
    .msg("'가능한 한 {dform[3]}'batchim(\"으로\", \"로\") 써야 합니다.").build(),
    
        *rule().id("OM_가능한 한_SUP").sup(2)
        .tag(Tag.주격조사).context()
        .tag_form(Tag.일반명사, "가능")
        .tag_form(Tag.형용사파생접미사, "하")
        .tag_form(Tag.관형사형전성어미, "ᆫ").build(),
        
        *rule().id("OM_가능한 한_SUP_2").sup(2)
        .tag_form(Tag.체언접두사, "불").context()
        .tag_form(Tag.일반명사, "가능")
        .tag_form(Tag.형용사파생접미사, "하")
        .tag_form(Tag.관형사형전성어미, "ᆫ")
        .AND(tag(Tag.일반부사), NOT(forms({"이른바", "거의", "상당히"})))
        .msg("'가능한 한 {dform[3]}'batchim(\"으로\", \"로\") 써야 합니다.").build(),

        *rule().id("OM_가능한 한_SUP_3").sup(2)
        .tag_form(Tag.보조사, "만").context()
        .tag_form(Tag.일반명사, "가능")
        .tag_form(Tag.형용사파생접미사, "하")
        .tag_form(Tag.관형사형전성어미, "ᆫ").build(),
    
    *rule().id("OM_쥐여 있다")
    .tag_form(Tag.동사, "쥐이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "있")
    .msg("'쥐어져 있다'가 올바른 표현입니다.").build(),

    *rule().id("OM_넣다 빼다")
    .id("OM_넣었다 빼다")
    .tag_form(Tag.동사, "넣")
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.동사, "빼").if_not_spaced()
    .msg("'넣었다 빼다'가 올바른 표현입니다.").build(),

    *rule().id("OM_명사뒤_동사없음")
    .tag(Tag.일반명사)
    .tag_form(Tag.연결어미, "으니")
    .msg("오타가 아닌가요?").build(),
    
    *rule().id("OM_연결어미어_종결어미")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .tag(Tag.종결어미)
    .tag(Tag.닫는부호).opt().context()
    .NOT(tag(Tag.인용격조사)).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"), ({dform[2]}, {dtag[2]}))\' 또는 \'merge(({dform[0]}, {dtag[0]}), ({dform[2]}, "종결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("OM_연결어미어_네")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.종결어미, "네").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"), ("네", "종결어미"))\' 또는 \'merge(({dform[0]}, {dtag[0]}), ("네", "종결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("OM_동사_주다_종결어미")
    .tag(Tag.동사)
    .AND(tags({Tag.동사, Tag.보조용언}), form("주"))
    .tag(Tag.종결어미)
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미")) merge(("주", "동사"), ({dform[2]}, "종결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("OM_말다_종결어미")
    .tag_form(Tag.보조용언, "마")
    .AND(tag(Tag.종결어미), forms({"렴", "려무나"}))
    .msg("'말{form[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.")
    .detail("동사의 원형은 '말다'입니다. '말다'를 활용할 때 '말다'의 받침인 'ㄹ'가 탈락하지 않습니다.").build(),

    *rule().id("OM_말다_종결어미_2")
    .tag_form(Tag.보조용언, "말")
    .tag_form(Tag.종결어미, "어")
    .tag(Tag.긍정지정사)
    .AND(tag(Tag.종결어미), forms({"렴", "려무나"}))
    .msg("'말{form[2]}'batchim(\"이\", \"가\") 올바른 표현입니다.")
    .detail("동사의 원형은 '말다'입니다. '말다'를 활용할 때 '말다'의 받침인 'ㄹ'가 탈락하지 않습니다.").build(),

    *rule().id("OM_말다_연결어미")
    .tag_form(Tag.보조용언, "말")
    .tag_form(Tag.연결어미, "어")
    .AND(tag(Tag.연결어미), forms({"라면서"}))
    .msg("'말{form[2]}'batchim(\"이\", \"가\") 올바른 표현입니다.")
    .detail("동사의 원형은 '말다'입니다. '말다'를 활용할 때 '말다'의 받침인 'ㄹ'가 탈락하지 않습니다.").build(),

    *rule().id("OM_말다_연결어미_2")
    .tag_form(Tag.보조용언, "마")
    .AND(tag(Tag.연결어미), forms({"라면서"}))
    .msg("'말{form[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.")
    .detail("동사의 원형은 '말다'입니다. '말다'를 활용할 때 '말다'의 받침인 'ㄹ'가 탈락하지 않습니다.").build(),

    *rule().id("OM_말다_연결어미_3")
    .tag_form(Tag.보조용언, "말")
    .tag_form(Tag.종결어미, "어")
    .tag(Tag.긍정지정사)
    .AND(tag(Tag.연결어미), forms({"라면서"}))
    .msg("'말{form[2]}'batchim(\"이\", \"가\") 올바른 표현입니다.")
    .detail("동사의 원형은 '말다'입니다. '말다'를 활용할 때 '말다'의 받침인 'ㄹ'가 탈락하지 않습니다.").build(),

    *rule().id("OM_동사_어도")
    .AND(tag(Tag.동사), forms({"쬐"}))
    .tag_form(Tag.보조사, "도")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어도", "연결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("OM_함께")
    .tags({Tag.접속조사, Tag.부사격조사}).context()
    .form("하")
    .tag_form(Tag.종결어미, "께")
    .msg("'함께'의 오타가 아닌가요?").build(),
    
    *rule().id("OM_스러운")
    .tag_form(Tag.형용사파생접미사규칙활용, "스럽")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'~스러운'을 '스런'으로 줄여 쓸 수 없습니다.").build(),

    *rule().id("OM_스러운_2")
    .AND(tag(Tag.형용사규칙활용), batchim("ᆸ"))
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'~스러운'을 '스런'으로 줄여 쓸 수 없습니다.").build(),
    
    *rule().id("OM_즐건")
    .tag_form(Tag.형용사규칙활용, "즐겁")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'즐거운'이 올바른 표현입니다.").build(),
    
    *rule().id("OM_초하룻날")
    .tag_form(Tag.일반명사, "초하루")
    .tag_form(Tag.일반명사, "날")
    .msg("'초하룻날'이 올바른 표현입니다.").build(),
    
    *rule().id("OM_~는 것/거")
    .form("하").context()
    .form("느")
    .AND(tag(Tag.의존명사), forms({"것", "거"})).context()
    .msg("'는'의 오타가 아닌가요?").build(),

    *rule().id("OM_~는 것/거_1")
    .form("재생하느")
    .msg("'재생하는'의 오타가 아닌가요?").build(),

    *rule().id("OM_다는")
    .AND(tag(Tag.동사), forms("나"))
    .tag_form(Tag.관형사형전성어미, "다는")
    .msg('\'merge(({form[0]}, "동사"), ("ᆫ다는", "관형사형전성어미"))\'이 올바른 표현입니다.').build(),

    *rule().id("OM_으로는")
    .AND(tag(Tag.부사격조사), forms({"으로", "로"})).context()
    .form("느").if_not_spaced()
    .msg("'는'의 오타가 아닌가요?").build(),
    
    *rule().id("OM_선어말어미 었 뒤_의존명사")
    .tags(TagGroup.용언)
    .tag_form(Tag.선어말어미, "었")
    .tag(Tag.의존명사).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"), ("던", "관형사형전성어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("OM_되었")
    .tag_form(Tag.보조사, "도")
    .tag_form(Tag.선어말어미, "었").context()
    .msg("'되'의 오타가 아닌가요?").build(),

    *rule().id("OM_만들어놔야/만들어나가야")
    .tag_form(Tag.동사, "만들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나")
    .tag_form(Tag.연결어미, "어야")
    .msg("'만들어놔야' 혹은 '만들어나가야'의 오타가 아닌가요?").build(),

    *rule().id("OM_굴다")
    .tag_form(Tag.형용사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.일반명사, "구")
    .AND(tag(Tag.긍정지정사), length(0)).context()
    .tag_form(Tag.연결어미, "면서").context()
    .NOT(form("동시")).context()
    .msg("'굴다'의 오타가 아닌가요?").build(),
    
    *rule().id("OM_다른")
    .tag_form(Tag.형용사, "다르")
    .tag_form(Tag.의존명사, "것").context()
    .msg("'다른'의 오타가 아닌가요?").build(),

    *rule().id("OM_쓸어 버리다")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.형용사, "어리").if_not_spaced()
    .msg("'쓸어 버리다'의 오타가 아닌가요?").build(),

    *rule().id("OM_스럽다")
    .tag_form(Tag.동사, "스")
    .tag_form(Tag.연결어미, "러")
    .tag(Tag.긍정지정사).opt().context()
    .tag_form(Tag.명사형전성어미, "기").context()
    .msg("'스럽다'의 오타가 아닌가요?").build(),

    *rule().id("OM_려면")
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "려고")
    .tag_form(Tag.보조용언, "하")
    .tag_form(Tag.연결어미, "며")
    .NOT(tag(Tag.일반명사)).opt().context()
    .NOT(tag(Tag.일반명사)).opt().context()
    .NOT(tag(Tag.일반명사)).opt().context()
    .tag(Tag.일반명사).context()
    .tag(Tag.주격조사).context()
    .msg("'하면'의 오타가 아닌가요?").build(),

    *rule().id("OM_끊임없이")
    .tag_form(Tag.일반명사, "끈")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .OR(tag_form(Tag.일반부사, "없이"), tag_form(Tag.형용사, "없"))
    .msg("'끊임없이'의 오타가 아닌가요?").build(),

    *rule().id("OM_물레방앗간").rank(2)
    .tag_form(Tag.일반명사, "물레방아간")
    .msg("'물레방아가 설치되어 있는 곳'의 의미라면 '물레방앗간'이 올바른 표현입니다.").build(),
    
    *rule().id("OM_다는 듯이")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.연결어미, "다")
    .tag_form(Tag.의존명사, "듯이")
    .msg("'다는 듯이'의 오타가 아닌가요?").build(),

    *rule().id("OM_~하 명사")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .msg("'{dform[0]}하는', '{dform[0]}한', '{dform[0]}해'의 오타가 아닌가요?").build(),

    *rule().id("OM_~지 않는 한")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않")
    .AND(tags({Tag.관형사, Tag.일반명사}), form("한"))
    .msg("'않는 한'의 오타가 아닌가요?").build(),

    *rule().id("OM_~을 때")
    .tags(TagGroup.용언)
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.종결어미, "으")
    .forms({"때", "경우"}).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"), ("을", "관형사형전성어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("OM_~해지다")
    .tag(Tag.어근)
    .tag_form(Tag.형용사파생접미사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.명사형전성어미, "기").if_not_spaced()
    .msg("'{dform[0]}해지기'의 오타가 아닌가요?").build(),

    *rule().id("OM_~야 하기")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어야")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.명사형전성어미, "기")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어야", "연결어미")) 하기\'의 오타가 아닌가요?').build(),
]

_ADD = [
    *rule().id("ADD_ㄹ_이르르다")
    .tag_form(Tag.동사, "이르르")
    .tags(TagGroup.어미)
    .msg('\'merge(("이르", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("ADD_ㄹ_으며")
    .tag_form(Tag.형용사, "힘들")
    .tag_form(Tag.연결어미, "으며")
    .msg("불필요한 '으'가 사용되었습니다.").build(),

    *rule().id("ADD_삼가다")
    .tag_form(Tag.동사, "삼가하")
    .msg("'삼가다'가 올바른 표현입니다.").build(),
    
    *rule().id("ADD_누렇다")
    .tag_form(Tag.형용사규칙활용, "누렇")
    .tag_form(Tag.종결어미, "네")
    .msg("'누러네'로 써야 합니다.").build(),

    *rule().id("ADD_되뇌다")
    .tag_form(Tag.동사, "되뇌이")
    .any()
    .msg("'merge((\"되뇌\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("ADD_들이키다")
    .tag_form(Tag.동사, "들이키")
    .NOT(tag_form(Tag.연결어미, "어")).context() # '들이켜 마시는 회복약이야!' 같은 경우에 오탐 발생
    .msg("'들이켜다'가 올바른 표현입니다.").build(),

    *rule().id("ADD_수두룩")
    .form("수두룩")
    .form("빽빽")
    .msg("'수두룩'이 올바른 표현입니다.('빽빽' 불필요)").build(),

    *rule().id("ADD_안줏거리")
    .tag_form(Tag.일반명사, "안주")
    .tag_form(Tag.의존명사, "거리")
    .if_not_spaced()
    .msg("'술과 함께 먹는 먹을거리'의 의미인 경우, '안줏거리'로 써야 합니다.")
    .build(),

    *rule().id("ADD_웃어른")
    .tag_form(Tag.일반명사, "윗")
    .tag_form(Tag.일반명사, "어른")
    .msg("'웃어른'이 올바른 표현입니다.").build(),

    *rule().id("ADD_ㄹ로")
    .forms({"여기"})
    .tag_form(Tag.부사격조사, "ᆯ로")
    .msg("'{form[0]}로'가 올바른 표현입니다.").build(),
    
    *rule().id("ADD_~하고")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .AND(tags({Tag.인용격조사, Tag.관형사, Tag.연결어미}), form("고")).if_not_spaced()
    .msg("'하고'의 오타가 아닌가요?").build(),

    *rule().id("ADD_ㄴ는")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.관형사형전성어미, "는")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("는", "관형사형전성어미"))\' 또는 \'merge(({dform[0]}, {dtag[0]}), ("ᆫ", "관형사형전성어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("ADD_ㄴ는다")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.종결어미, "는다")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆫ", "관형사형전성어미"), ("다", "종결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("ADD_~하지 말라는")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "ᆯ지")
    .tag_form(Tag.동사, "말").context()
    .tag_form(Tag.연결어미, "라는").context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("지", "연결어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("ADD_하더라도")
    .AND(tags({Tag.동사, Tag.보조용언, Tag.동사파생접미사, Tag.형용사파생접미사}), form("하"))
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.연결어미, "더라도")
    .msg("'하더라도'의 오타가 아닌가요?").build(),

    *rule().id("ADD_~어 있다")
    .AND(tag(Tag.동사), forms({"달리", "알리"}))
    .tag_form(Tag.연결어미, "어서")
    .tag_form(Tag.보조용언, "있").if_not_spaced()
    .msg('\'merge(({form[0]}, "동사"), ("어", "연결어미")) 있다\'의 오타가 아닌가요?').build(),

    *rule().id("ADD_뒤+명사")
    .tag_form(Tag.일반명사, "뒷")
    .AND(tag(Tag.일반명사), forms({"내용", "문장", "글자"}))
    .msg("'뒤 {form[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("ADD_게끔")
    .tag_form(Tag.연결어미, "겠끔")
    .msg("'게끔'이 올바른 표현입니다.").build(),

    *rule().id("ADD_띄다")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "띄")
    .tag_form(Tag.동사파생접미사, "이")
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'띄는'이 올바른 표현입니다.").build(),

    *rule().id("ADD_놔두다")
    .tag_form(Tag.동사, "놨두")
    .msg("'놔두다'가 올바른 표현입니다.").build(),

    *rule().id("ADD_면서")
    .AND(tags(TagGroup.용언), batchim("ᆯ"))
    .tag_form(Tag.연결어미, "으면서")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("면서", "연결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("ADD_~하다")
    .AND(tag(Tag.일반명사), forms({"동일"}))
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .tag_form(Tag.종결어미, "ᆫ다").if_overlapped()
    .msg("'{form[0]}하다'의 오타가 아닌가요?").build(),
]

_REP = [
    *rule().id("REP_였")
    .tag_form(Tag.일반부사, "같이").context()
    .tag_form(Tag.선어말어미, "었")
    .msg("'였'으로 써야 합니다.").build(),

    *rule().id("REP_으로써")
    .tags(TagGroup.용언).context()
    .AND(tag(Tag.명사형전성어미), forms({"ᆷ", "음"})).context()
    .tag_form(Tag.부사격조사, "으로서")
    .msg("'으로써'가 올바른 표현입니다.")
    .detail("'으로서'는 자격, '으로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '으로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '으로써'를 사용하여야 합니다.").build(),
    
    *rule().id("REP_으로서/로서_1")
    .AND(tag(Tag.부사격조사), forms({"으로써", "로써"}))
    .tag(Tag.보조사).opt().context()
    .tag(Tag.일반부사).opt().context()
    .AND(tag(Tag.일반명사), forms({"쓸모", "유일", "칭송", "손색"})).context()
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),

    *rule().id("REP_으로서/로서_2")
    .AND(tag(Tag.부사격조사), forms({"으로써", "로써"}))
    .tag_form(Tag.관형격조사, "의").context()
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),

    *rule().id("REP_으로서/로서_3")
    .tags({Tag.일반명사, Tag.고유명사, Tag.수사}).context()
    .AND(tag(Tag.부사격조사), forms({"으로써", "로써"}))
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.관형사형전성어미, "던").context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "으로").context()
    .tag_form(Tag.구분부호, ",").context()
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),

    *rule().id("REP_으로서/로서_4")
    .tag(Tag.수사).context()
    .AND(tag(Tag.부사격조사), forms({"으로써", "로써"}))
    .tag(Tag.일반부사).opt().context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.선어말어미, "었었").context()
    .tag_form(Tag.연결어미, "으며").context()
    .tag_form(Tag.구분부호, ",").context()
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),

    *rule().id("REP_으로서/로서_5_대성할 그릇")
    .tag(Tag.일반명사).context()
    .tag(Tag.명사파생접미사).opt().context()
    .AND(tag(Tag.부사격조사), forms({"으로써", "로써"}))
    .tag_form(Tag.일반명사, "대성").context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag(Tag.일반명사).context()
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),
    
    *rule().id("REP_으로서/로서_5_~라는 의미로서")
    .tag_form(Tag.연결어미, "라는").context()
    .tag_form(Tag.일반명사, "의미").context()
    .tag_form(Tag.부사격조사, "로써")
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),

    *rule().id("REP_로서")
    .AND(tag(Tag.일반명사), forms({"현재", "당시"})).context()
    .tag_form(Tag.부사격조사, "로써")
    .msg("'로서'가 올바른 표현입니다.")
    .detail("'로서'는 자격, '로써'는 수단을 나타냅니다. '선생으로서의 의무'는 선생이라는 위치를 의미하므로 '로서'를 사용하여야 합니다. '매로써 학생들을 다스렸다'는 '매를 이용해서'를 의미하므로 '로써'를 사용하여야 합니다.").build(),

    *rule().id("REP_로서_살기")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "로써")
    .tag_form(Tag.동사, "살").context()
    .tag_form(Tag.명사형전성어미, "기").context()
    .tag_form(Tag.부사격조사, "로").context()
    .tag_form(Tag.일반명사, "결심").context()
    .msg("'로서'가 올바른 표현입니다.").build(),

    *rule().id("REP_로서는_뛰어나지만")
    .tag_form(Tag.부사격조사, "로써")
    .tag_form(Tag.보조사, "는").context()
    .tag_form(Tag.형용사, "뛰어나").context()
    .tag_form(Tag.연결어미, "지만").context()
    .msg("'로서'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_이로써")
    .tag_form(Tag.대명사, "이")
    .tag_form(Tag.부사격조사, "로서")
    .msg("'이것으로'의 의미일 경우 '이로써'가 올바른 표현입니다. (예시: 이로써 회의를 마치겠습니다.)").build(),

    *로서_combinations("파트너", Tag.일반명사, "협력", Tag.일반명사),
    *로서_combinations("브랜드", Tag.일반명사, "자리잡", Tag.동사),
    *로서_combinations("브랜드", Tag.일반명사, "자리매김", Tag.일반명사),
    *으로서_combinations("대장군", Tag.일반명사, "활약", Tag.일반명사),
    *으로서_combinations("본인", Tag.일반명사, "는", Tag.보조사),

    *rule().id("REP_든_1")
    .tag_form(Tag.동사, "그러").context()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"던가", "던지", "던"}))
    .NOT(OR(tag_form(Tag.의존명사, "간"), tag_form(Tag.보조용언, "말"))).context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_2")
    .AND(tag(Tag.연결어미), forms({"던가", "던지", "던"}))
    .OR(tag_form(Tag.의존명사, "간"), tag_form(Tag.보조용언, "말")).context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),   

    *rule().id("REP_든_3")
    .AND(tag(Tag.연결어미), forms({"던지", "던", "던가", "든지", "든", "든가"})).context()
    .any().context()
    .any().context().opt()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"던가", "던지", "던"}))
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_3_1")
    .AND(tag(Tag.연결어미), forms({"던가", "던지", "던"}))
    .any().context()
    .any().context().opt()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"던지", "던", "던가", "든지", "든", "든가"})).context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),
    
    *rule().id("REP_든_4")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "것").context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "라던지")
    .msg("'라든지'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),
    
    *rule().id("REP_든_4_1")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "것").context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.관형사형전성어미, "라던")
    .tag_form(Tag.의존명사, "지")
    .msg("'라든지'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_5")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "던")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "던").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_5_1")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "던").context()
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "던")
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_6_든 간에")
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.관형사형전성어미, "던")
    .tag_form(Tag.의존명사, "간").context()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_7_든 ~ 마음")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "던")
    .any().context()
    .any().opt().context()
    .AND(tag(Tag.일반명사), forms({"마음", "맘"})).context()
    .tag(Tag.긍정지정사).context()
    .tag(Tag.종결어미).context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_8_어쩌건")
    .tag_form(Tag.관형사형전성어미, "던")
    .tag_form(Tag.동사, "어쩌").context()
    .tag_form(Tag.연결어미, "건").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_9_어떤 O건")
    .tag_form(Tag.관형사, "어떤").context()
    .tag(Tag.일반명사).context()
    .tag(Tag.명사파생접미사).opt().context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.관형사형전성어미, "던")
    .tag_form(Tag.일반부사, "일단").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가_1_든가 하는 식")
    .tag_form(Tag.연결어미, "던가")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "식").context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),
    
    *rule().id("REP_든가_2_든가 아니면")
    .tag_form(Tag.연결어미, "던가")
    .tag(Tag.구분부호).opt().context()
    .tag(Tag.부정지정사).context()
    .tag_form(Tag.연결어미, "면").context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가_3_이나 O든가")
    .tag_form(Tag.보조사, "이나").context()
    .tags(TagGroup.용언).context()
    .tag(Tag.선어말어미).opt().context()
    .AND(tags({Tag.연결어미, Tag.종결어미}), forms({"던가", "던지", "던가요"}))
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가_하는 걸 보면")
    .tag_form(Tag.연결어미, "ᆫ다던가")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .AND(tag(Tag.의존명사), forms({"거", "것"})).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "보").context()
    .tag_form(Tag.연결어미, "면").context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가_일반부사")
    .tag_form(Tag.연결어미, "던가")
    .tag_form(Tag.구분부호, ",").opt().context()
    .AND(tag(Tag.일반부사), forms({"아예", "그냥"})).context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),
    
    *rule().id("REP_든가_아니면")
    .tag_form(Tag.연결어미, "던가")
    .tag_form(Tag.구분부호, ",").opt().context()
    .tag(Tag.부정지정사).context()
    .tag_form(Tag.연결어미, "면").context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가 해서")
    .tag_form(Tag.연결어미, "던가")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.연결어미, "어서").context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가_좀 ~든가")
    .tag_form(Tag.일반부사, "좀").context()
    .tag(Tag.동사).context()
    .tag_form(Tag.연결어미, "어").opt().context()
    .tag_form(Tag.보조용언, "주").opt().context()
    .tag_form(Tag.종결어미, "던가")
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든가_~에")
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "라던가")
    .any().opt().context()
    .any().opt().context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든지_아니면 O이라도")
    .AND(tag(Tag.연결어미), forms({"던지", "던가", "ᆫ다던가", "는다던가", "ᆫ다던지", "다던지", "라던지"}))
    .tag(Tag.부정지정사).context()
    .tag_form(Tag.연결어미, "면").context()
    .any().context()
    .any().opt().context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.연결어미, "라도").context()
    .msg("'든지'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든지_~지 말든가")
    .tag_form(Tag.연결어미, "지").context()
    .any().opt().context()
    .tag_form(Tag.보조용언, "말").context()
    .form("던가")
    .msg("'든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든지_몇O이든지")
    .tag_form(Tag.수사, "몇").context()
    .tag(Tag.의존명사).context()
    .tag_form(Tag.긍정지정사, "이").context()
    .tag_form(Tag.연결어미, "던지")
    .OR(tag_form(Tag.일반명사, "상관"), tag_form(Tag.일반부사, "상관없이")).context()
    .msg("'든지'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),
    
    *rule().id("REP_든지_하든지 하다")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.연결어미, "던지")
    .tag_form(Tag.동사, "하").context()
    .msg("'든지'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든지_1")
    .tag_form(Tag.종결어미, "다")
    .tag_form(Tag.보조사, "던지")
    .any().context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .forms({"ᆫ다던가", "는다던가", "ᆫ다던지", "다던지"}).context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든지_1_1")
    .tag_form(Tag.종결어미, "다").context()
    .tag_form(Tag.보조사, "던지").context()
    .any().context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .forms({"ᆫ다던가", "는다던가", "ᆫ다던지", "다던지"})
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든지_1_2")
    .tag_form(Tag.종결어미, "다")
    .tag_form(Tag.보조사, "던지")
    .any().context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.종결어미, "다").context()
    .tag_form(Tag.보조사, "던지").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든지_1_3")
    .tag_form(Tag.종결어미, "다").context()
    .tag_form(Tag.보조사, "던지").context()
    .any().context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.종결어미, "다")
    .tag_form(Tag.보조사, "던지")
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),
    
    *rule().id("REP_다든지_4")
    .tag_form(Tag.연결어미, "ᆫ다던지")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.연결어미, "면").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든가_1")
    .AND(tag(Tag.연결어미), forms({"라며", "라고"})).context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"ᆫ다던가"}))
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든가_1_1")
    .AND(tag(Tag.연결어미), forms({"라며", "라고"})).context()
    .tags(TagGroup.용언).context()
    .tag(Tag.연결어미).context()
    .tags(TagGroup.용언).context()
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"ᆫ다던가"}))
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든가_2")
    .forms({"ᆫ다던가", "는다던가", "ᆫ다던지", "다던지", "던가"})
    .any().context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .forms({"ᆫ다던가", "는다던가", "ᆫ다던지", "다던지"}).context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_다든가_2_1")
    .forms({"ᆫ다던가", "는다던가", "ᆫ다던지", "다던지", "던가"}).context()
    .any().context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .forms({"ᆫ다던가", "는다던가", "ᆫ다던지", "다던지", "던가"})
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_는다든가_3")
    .form("는다던가")
    .tag_form(Tag.동사, "하").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_라든가_1")
    .tag_form(Tag.연결어미, "라던가")
    .tag_form(Tag.주격조사, "가").context()
    .msg("'라든가'가 돌바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_라든가_2")
    .tag_form(Tag.연결어미, "라던가")
    .tag_form(Tag.보조사, "는").context()
    .msg("'라든가'가 돌바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_라든가_3")
    .tag_form(Tag.연결어미, "라던가")
    .tag(Tag.체언접두사).opt().context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.동사파생접미사).opt().context()
    .tag(Tag.명사형전성어미).opt().context()
    .tag_form(Tag.형용사, "같").context()
    .tag_form(Tag.관형사형전성어미, "은").context()
    .msg("'라든가'가 돌바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_라든가_예를 들면")
    .tag_form(Tag.일반명사, "예").context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "들").context()
    .tag(Tag.연결어미).context()
    .any().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("라던가"))
    .msg("'라든가'가 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_든_동일하다")
    .tags(TagGroup.용언).context()
    .OR(tag_form(Tag.관형사형전성어미, "던"), tag_form(Tag.연결어미, "던지"))
    .tag_form(Tag.일반명사, "동일").context()
    .msg("'든'이 올바른 표현입니다.")
    .detail("'든'은 선택의 가능성, '던'은 과거의 사실을 나타냅니다. '사과는 먹든지 말든지'의 경우는 선택을 나타내므로 '든', '내가 먹던 사과'는 과거의 일이므로 '던'을 사용해야 합니다.").build(),

    *rule().id("REP_대로_1")
    .tag_form(Tag.관형사형전성어미, "던").context()
    .tag_form(Tag.의존명사, "데")
    .tag_form(Tag.부사격조사, "로")
    .tag_form(Tag.동사, "하").context()
    .msg("'대로'가 올바른 표현입니다.").build(),

    *rule().id("REP_대로_2")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.형용사, "있").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "데")
    .tag_form(Tag.부사격조사, "로")
    .msg("'대로'가 올바른 표현입니다.").build(),

    *rule().id("REP_대로_3_살다")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.의존명사, "데")
    .tag_form(Tag.부사격조사, "로")
    .tag_form(Tag.동사, "살").context()
    .tag_form(Tag.연결어미, "고").context()
    .msg("'대로'가 올바른 표현입니다.").build(),

    *rule().id("REP_~께")
    .AND(tags({Tag.종결어미, Tag.연결어미}), forms({"ᆯ께", "ᆯ께요"}))
    .msg("'-ᆯ게'로 써야 합니다.").build(),

    *rule().id("REP_되레")
    .tag_form(Tag.일반부사, "되려")
    .msg("'오히려'의 의미라면 '되레'가 올바른 표현입니다. 예시: 그 사람이 되레 화를 냈다.").build(),

    *rule().id("REP_인마")
    .tag_form(Tag.감탄사, "임마")
    .msg("'인마'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_물끄러미")
    .tag_form(Tag.일반명사, "멀끄러미")
    .msg("'물끄러미'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_MAG_채")
    .form("체")
    .form("안").context()
    .form("되").context()
    .tags({Tag.연결어미, Tag.선어말어미}).context()
    .msg("'현저히 모자라다'의 의미로는 '채'가 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_채_2")
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.일반부사, "안").context()
    .tag_form(Tag.동사, "되").context()
    .msg("'채'가 올바른 표현입니다.").build(),

    *rule().id("REP_NNB_채")
    .AND(tag(Tag.동사), forms({"남기"})).context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "체")
    .msg("'채'의 오타가 아닌가요?").build(),

    *rule().id("REP_NNB_채_2")
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'채'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_NNB_채_3")
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'채'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_NNB_채_4")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .tag_form(Tag.관형사형전성어미, "은").context()
    .tag_form(Tag.의존명사, "체").if_spaced()
    .tag(Tag.일반명사).context()
    .tags({Tag.동사파생접미사, Tag.관형격조사}).context()
    .msg("'채'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_NNB_채_5")
    .tag_form(Tag.보조용언, "못하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.일반부사, "그대로").context()
    .msg("'채'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_NNB_채_6")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.의존명사, "체")
    .tag_form(Tag.일반부사, "점점").context()
    .msg("'채'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_NNB_채_7")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.의존명사, "체")
    .tag(Tag.일반명사).context()
    .msg("'채'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_~인 양")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.의존명사, "냥")
    .msg("'~인 양'이 올바른 표현입니다.").build(),

    *rule().id("REP_마냥")
    .tag_form(Tag.부사격조사, "마냥")
    .msg("'마냥'은 비표준어이므로 '처럼', '같은'을 사용할 것을 권장합니다.").build(),
    
    *rule().id("REP_예요")
    .AND(tags({Tag.일반명사, Tag.의존명사, Tag.고유명사, Tag.명사파생접미사, Tag.명사형전성어미}), no_batchim())
    .tag_form(Tag.긍정지정사, "이").opt()
    .tag_form(Tag.종결어미, "에요")
    .msg("'{dform[0]}예요'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_냬_녜")
    .form("녜")
    .msg("'~냐고 해'의 줄임말은 '냬'가 올바른 표현입니다.").build(),

    *rule().id("REP_명사+채")
    .tag(Tag.일반명사)
    .tag_form(Tag.명사파생접미사, "채")
    .msg("'그대로, 전부'의 의미인 경우 '{dform[0]}째'가 올바른 표현입니다.").build(),

    *rule().id("REP_명사+채_2")
    .forms(째_TARGETS)
    .tag_form(Tag.의존명사, "채").if_not_spaced()
    .msg("'{form[0]}째'가 올바른 표현입니다.").build(),

    *rule().id("REP_넓적")
    .tag_form(Tag.어근, "넓쩍")
    .msg("'넓적'이 올바른 표현입니다.").build(),

    *rule().id("REP_애초에")
    .tag_form(Tag.일반명사, "에초")
    .tags({Tag.부사격조사, Tag.보조사})
    .msg("'애초{dform[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_마저")
    .tag_form(Tag.보조사, "마져")
    .msg("'마저'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_꽤나")
    .tag_form(Tag.일반부사, "꾀나")
    .msg("'꽤나'의 오타가 아닌가요?").build(),

    *rule().id("REP_힌다")
    .tag(Tag.연결어미).context()
    .form("힌다")
    .msg("'한다'의 오타가 아닌가요?").build(),

    *rule().id("REP_량")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.일반명사, "량")
    .msg("'양'의 오타가 아닌가요?").build(),

    *rule().id("REP_았다")
    .tag(Tag.동사)
    .tag_form(Tag.동사, "있").if_not_spaced()
    .tag(Tag.종결어미)
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"), ({dform[2]}, {dtag[2]}))\'의 오타가 아닌가요?').build(),

    *rule().id("REP_연결어미_주격조사_려다")
    .tag_form(Tag.연결어미, "려").context()
    .tag_form(Tag.주격조사, "가")
    .msg("'려다'의 오타가 아닌가요?").build(),

    *rule().id("REP_끝없이")
    .tag_form(Tag.동사, "끊")
    .tag_form(Tag.일반부사, "없이")
    .msg("'끝없이' 또는 '끊임없이'의 오타가 아닌가요?").build(),

    *rule().id("REP_EC_게")
    .tag(Tag.보격조사).context()
    .tag(Tag.부정지정사).context()
    .form("개").if_not_spaced()
    .tag_form(Tag.동사, "되").context()
    .msg("'게'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_EF_을게요")
    .tag_form(Tag.종결어미, "을께요")
    .msg("'게요'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_EC_어야")
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.동사파생접미사, Tag.선어말어미})
    .tag_form(Tag.연결어미, "여야")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"어야\", \"연결어미\"))'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_그다지")
    .tag_form(Tag.일반부사, "그닥")
    .msg("'그닥'은 비표준어이므로 '그다지'로 쓸 것을 권장합니다.").build(),
    
    *rule().id("REP_천")
    .tag_form(Tag.수사, "쳔")
    .msg("'천'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_O이여서")
    .any_batchim().context()
    .tag(Tag.긍정지정사)
    .tag_form(Tag.연결어미, "여서")
    .msg("'이어서'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_금세")
    .tag_form(Tag.일반부사, "금새")
    .msg("'금세'가 올바른 표현입니다.").build(),

    *rule().id("REP_ㄹ는지")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "ᆯ런지")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆯ는지", "연결어미"))\'가 올바른 표현입니다.').build(),
    
    *rule().id("REP_MM_여러")
    .tag_form(Tag.관형사, "여려")
    .msg("'여러'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_MM_여러_2")
    .AND(tag(Tag.보조사), forms({"은", "는"})).context()
    .tag_form(Tag.형용사, "여리")
    .tag_form(Tag.연결어미, "어")
    .tag(Tag.일반명사).context()
    .forms({"를", "을", "에"}).context()
    .msg("'여러'의 오타가 아닌가요?").build(),

    *rule().id("REP_MM_여러_3")
    .tag_form(Tag.형용사, "여리")
    .tag_form(Tag.연결어미, "어")
    .AND(tag(Tag.일반명사), forms({"방면"})).context()
    .msg("'여러'의 오타가 아닌가요?").build(),

    *rule().id("REP_MM_여러_4")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.형용사, "여리")
    .tag_form(Tag.연결어미, "어")
    .msg("'여러'의 오타가 아닌가요?").build(),

    *rule().id("REP_ㄴ다잖아")
    .tags(TagGroup.용언)
    .tag_form(Tag.종결어미, "ᆫ대")
    .tag_form(Tag.종결어미, "잖아")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆫ다", "종결어미"))잖아\'가 올바른 표현입니다.').build(),

    *rule().id("REP_~수도 있다")
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "수").context()
    .tag(Tag.긍정지정사).context().opt()
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.보조용언, "있").context()
    .msg("'도'의 오타가 아닌가요?").build(),

    *rule().id("REP_~게나마")
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.보조용언, "말")
    .tag_form(Tag.연결어미, "나")
    .msg("'게나마'의 오타가 아닌가요?").build(),

    *rule().id("REP_~게나마_2")
    .tag_form(Tag.연결어미, "게")
    .tag_form(Tag.일반명사, "마나")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'게나마'의 오타가 아닌가요?").build(),

    # '여럿이서도' 오탐으로 일반명사 제외
    *rule().id("REP_에서도_1")
    .tags({Tag.고유명사, Tag.의존명사, Tag.명사형전성어미, Tag.알파벳}).context()
    .tag_form(Tag.부사격조사, "이서")
    .tag_form(Tag.보조사, "도")
    .msg("'에서도'의 오타가 아닌가요?").build(),

    *rule().id("REP_에서도_2")
    .tags({Tag.일반명사, Tag.고유명사, Tag.의존명사, Tag.명사형전성어미, Tag.알파벳}).context()
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.부사격조사, "서")
    .tag_form(Tag.보조사, "도")
    .msg("'에서도'의 오타가 아닌가요?").build(),

    *rule().id("REP_에서도_3")
    .tags({Tag.일반명사, Tag.고유명사, Tag.의존명사, Tag.명사형전성어미, Tag.알파벳}).context()
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.동사, "서").if_not_spaced()
    .tag_form(Tag.연결어미, "어도")
    .msg("'에서도'의 오타가 아닌가요?").build(),

    *rule().id("REP_제일")
    .tag_form(Tag.일반부사, "재일")
    .tag_form(Tag.형용사, "좋").context()
    .msg("'제일'의 오타가 아닌가요?").build(),

    *rule().id("REP_고이")
    .tag_form(Tag.일반명사, "고히")
    .msg("'고이'가 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_나지막이")
    .AND(tag(Tag.일반부사), forms({"나지막히", "나즈막이", "나즈막히"}))
    .msg("'나지막이'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_거꾸로")
    .tag_form(Tag.일반부사, "꺼꾸로")
    .msg("'거꾸로'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_짤막")
    .tag_form(Tag.어근, "짧막")
    .msg("'짤막'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_그나마")
    .tag_form(Tag.일반부사, "그마마")
    .msg("'그나마'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_네댓")
    .tag_form(Tag.수사, "너댓")
    .msg("'네댓'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_갈 데까지 가다")
    .tag_form(Tag.동사, "가").context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.일반명사, "때")
    .tag_form(Tag.보조사, "까지").context()
    .tag_form(Tag.동사, "가").context()
    .msg("'데'가 올바른 표현입니다.").build(),

    *rule().id("REP_~건대")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "건데").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("건대", "연결어미"))\'의 오타가 아닌가요?')
    .detail("'내가 보건대 이 집은 1억 원은 나갈 것 같다.' 등, 화자가 보고 들은 것이나 바라는 것, 생각하는 것임을 드러낼 때는 '건대'를 사용해야 합니다.").build(),

    *rule().id("REP_계속")
    .tag_form(Tag.일반부사, "걔속")
    .msg("'계속'이 올바른 표현입니다.").build(),

    *rule().id("REP_다짜고짜")
    .tag_form(Tag.일반부사, "다짜고자")
    .msg("'다짜고짜'가 올바른 표현입니다.").build(),

    *rule().id("REP_물론")
    .tag_form(Tag.일반부사, "몰론")
    .msg("'물론'의 오타가 아닌가요?").build(),

    *rule().id("REP_똑같은")
    .tag_form(Tag.형용사, "똑같")
    .tag_form(Tag.관형격조사, "의")
    .msg("'똑같은'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_쌩O")
    .tag_form(Tag.체언접두사, "쌩")
    .tag(Tag.일반명사)
    .msg("'생{dform[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("REP_니까")
    .tag_form(Tag.종결어미, "나끼")
    .msg("'니까'의 오타가 아닌가요?").build(),

    *rule().id("REP_먼저")
    .tag_form(Tag.일반부사, "먼져")
    .msg("'먼저'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_~도 있다")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "도")
    .tag_form(Tag.형용사, "있").context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("고", "연결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("REP_가리지 않다")
    .tag_form(Tag.동사, "가지")
    .tag_form(Tag.연결어미, "리")
    .tag_form(Tag.보조용언, "않").context()
    .msg("'가리지'의 오타가 아닌가요?").build(),

    *rule().id("REP_야박")
    .form("얄박")
    .tag_form(Tag.형용사파생접미사, "하").context()
    .msg("'야박'의 오타가 아닌가요?").build(),

    *rule().id("REP_에서").rank(2)
    .tag_form(Tag.부사격조사, "에")
    .form("허").if_not_spaced()
    .NOT(length(0)).if_spaced().context() # 무언가 띄어져 있는 것이 있거나 아예 EOF인 경우
    .msg("'에서'의 오타가 아닌가요?").build(),

    *rule().id("REP_에서_2").rank(2)
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.동사, "허").if_not_spaced()
    .tag_form(Tag.연결어미, "어")
    .msg("'에서'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_깍듯이")
    .tag_form(Tag.동사, "깎")
    .tag_form(Tag.연결어미, "듯이")
    .tag_form(Tag.동사, "대하").context()
    .msg("'예의범절을 갖추어'의 의미로는 '깍듯이'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_웬")
    .tag_form(Tag.관형사, "왠")
    .msg("'웬'이 올바른 표현입니다.").build(),

    *rule().id("REP_한테")
    .tag_form(Tag.부사격조사, "한태")
    .msg("'한테'의 오타가 아닌가요?").build(),

    *rule().id("REP_에_~에 비해")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.동사, "비하").context()
    .msg("'~에 비하다'가 올바른 표현입니다.").build(),

    *rule().id("REP_에_~에 대한")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.동사, "대하").context()
    .tags({Tag.관형사형전성어미, Tag.연결어미}).context()
    .msg("'에'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_아니냐며")
    .tag(Tag.부정지정사).context()
    .tag_form(Tag.연결어미, "나")
    .tag(Tag.긍정지정사).opt().context()
    .tag_form(Tag.연결어미, "며").context()
    .msg("'냐'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_둥")
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.의존명사, "둥")
    .msg("'등'이 올바른 표현입니다.").build(),

        *rule().id("REP_둥_SUP_1").sup_all()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "둥")
        .any().context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "둥").context().build(),

        *rule().id("REP_둥_SUP_2").sup_all()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "둥").context()
        .any().context()
        .tag_form(Tag.관형사형전성어미, "는").context()
        .tag_form(Tag.의존명사, "둥").build(),
    
    *rule().id("REP_벌려도")
    .tag_form(Tag.관형사, "별")
    .tag_form(Tag.연결어미, "려")
    .tag_form(Tag.보조사, "도")
    .msg("'벌려도'의 오타가 아닌가요?").build(),

    *rule().id("REP_하마터면")
    .tag_form(Tag.일반부사, "하마타면")
    .msg("'하마터면'의 오타가 아닌가요?").build(),

    *rule().id("REP_기어코")
    .form("기여")
    .form("코").if_not_spaced()
    .tag(Tag.긍정지정사).opt()
    .NOT(tag_form(Tag.연결어미, "자")).context()
    .msg("'기어코'의 오타가 아닌가요?").build(),

        *rule().id("REP_기어코_SUP").sup(2)
        .form("기여")
        .form("코").if_not_spaced()
        .tag(Tag.긍정지정사).context()
        .tag_form(Tag.연결어미, "자").context().build(),

    *rule().id("REP_기여코_2")
    .form("기여코")
    .msg("'기어코'의 오타가 아닌가요?").build(),

    *rule().id("REP_씩")
    .tag(Tag.숫자).context()
    .forms(단위의존명사_FORMS - {"년"} | 단위일반명사_FORMS).context()
    .tag_form(Tag.명사파생접미사, "식").if_not_spaced()
    .msg("'씩'의 오타가 아닌가요?").build(),

    *rule().id("REP_상당히")
    .tag_form(Tag.일반명사, "상단")
    .tag_form(Tag.연결어미, "히").if_not_spaced()
    .msg("'상당히'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_해이하다")
    .tag_form(Tag.어근, "헤이")
    .tag_form(Tag.형용사파생접미사, "하").context()
    .msg("'해이'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_XR_나지막")
    .tag_form(Tag.어근, "나즈막")
    .msg("'나지막'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_XR_흐뭇")
    .tag_form(Tag.어근, "흐믓")
    .msg("'흐뭇'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_MAG_제대로")
    .AND(tag(Tag.일반부사), forms({"제데로", "재대로"}))
    .msg("'제대로'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_MAG_어느새")
    .tag_form(Tag.일반부사, "어느세")
    .msg("'어느새'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_XSN_번째")
    .tag(Tag.숫자)
    .tag_form(Tag.의존명사, "번")
    .form("재").if_not_spaced()
    .msg("'{dform[0]}번째'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_MAG_그대로")
    .tag_form(Tag.일반부사, "그데로")
    .msg("'그대로'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_XSV_대다")
    .AND(tag(Tag.어근), forms({"빈둥", "치근덕"})).context()
    .AND(tags({Tag.동사파생접미사, Tag.동사}), forms({"되", "데"}))
    .msg("'{form[0]}대다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_MAG_거저")
    .tag_form(Tag.일반부사, "거져")
    .msg("'거저'의 오타가 아닌가요?").build(),

    *rule().id("REP_XR_추레")
    .tag_form(Tag.어근, "추례")
    .msg("'추레'의 오타가 아닌가요?").build(),

    *rule().id("REP_MAG_상당히")
    .tag_form(Tag.일반부사, "상당희")
    .msg("'상당히'의 오타가 아닌가요?").build(),

    *rule().id("REP_JKG_의")
    .tag_form(Tag.일반명사, "하늘").context()
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.일반명사, "별").context()
    .tag_form(Tag.동사, "따").context()
    .tag_form(Tag.명사형전성어미, "기").context()
    .msg("'의'가 올바른 표현입니다.").build(),

    *rule().id("REP_JKG_의_2")
    .tag_form(Tag.일반명사, "빛").context()
    .tag_form(Tag.부사격조사, "에")
    .tag_form(Tag.일반명사, "속도").context()
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'의'가 올바른 표현입니다.").build(),

    *rule().id("REP_JKG_의_3")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.명사파생접미사, "상").context()
    .tag_form(Tag.부사격조사, "에")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "에").context()
    .msg("'의'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_JKG_의_4")
    .tag_form(Tag.관형격조사, "에")
    .tag(Tag.일반명사).opt()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "따르").context()
    .tag_form(Tag.연결어미, "면").context()
    .msg("'의'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_JKG_의_5_에 맞게")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "에")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "맞").context()
    .tag_form(Tag.연결어미, "게").context()
    .msg("'의'의 오타가 아닌가요?").build(),

    *rule().id("REP_JKG_의_6_원래의")
    .tag_form(Tag.일반명사, "원래").context()
    .tag_form(Tag.관형격조사, "에").if_not_spaced()
    .tag(Tag.일반명사).context()
    .msg("'의'가 올바른 표현입니다.").build(),

    *rule().id("REP_JKG_의_7_~만의")
    .tags({Tag.일반명사, Tag.대명사}).context()
    .tag(Tag.명사파생접미사).opt().context()
    .tag_form(Tag.보조사, "만").context()
    .tag_form(Tag.관형격조사, "에")
    .tag(Tag.일반명사).context()
    .msg("'의'의 오타가 아닌가요?").build(),
        
    *rule().id("REP_JKB_에")
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.동사, "관하").context()
    .msg("'에'의 오타가 아닌가요?").build(),

    *rule().id("REP_JKB_에_2")
    .tag_form(Tag.일반명사, "가뭄").context()
    .tag_form(Tag.관형격조사, "의")
    .tag_form(Tag.일반명사, "단비").context()
    .msg("'에'가 올바른 표현입니다.")
    .detail("'가뭄에 단비'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_JKB_에_3_일반명사")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.관형격조사, "의").context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.관형격조사, "의")
    .AND(tag(Tag.일반명사), forms({"적응"})).context()
    .msg("'의'의 오타가 아닌가요?").build(),

    *rule().id("REP_MAG_외로이")
    .tag_form(Tag.일반부사, "외로")
    .tag_form(Tag.부사파생접미사, "히")
    .msg("'외로이'가 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_외로이_2")
    .tag_form(Tag.일반명사, "외로히")
    .msg("'외로이'가 올바른 표현입니다.").build(),

    *rule().id("REP_EC_면")
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.동사, "보").context()
    .tag_form(Tag.연결어미, "먼")
    .msg("'면'의 오타가 아닌가요?").build(),

    *rule().id("REP_MAG_왠지")
    .tag_form(Tag.일반부사, "왼지")
    .msg("'왠지'의 오타가 아닌가요?").build(),

    *rule().id("REP_XPN_재구성")
    .tag_form(Tag.관형사, "제")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "되").context()
    .msg("'재'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_MAG_마음대로")
    .tag_form(Tag.일반명사, "마음")
    .tag_form(Tag.의존명사, "데").if_not_spaced()
    .tag_form(Tag.부사격조사, "로")
    .msg("'마음대로'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_MAG_하릴없이").rank(2)
    .tag_form(Tag.동사, "하")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.일반명사, "일").if_not_spaced()
    .tag_form(Tag.일반부사, "없이").if_not_spaced()
    .msg("'하릴없이'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_NNB_테면")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆯ", "을"})).context()
    .tag_form(Tag.동사, "태").if_spaced()
    .tag_form(Tag.연결어미, "면")
    .msg("'테면'이 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_섬뜩").rank(2)
    .tag_form(Tag.일반명사, "섬")
    .tag_form(Tag.일반명사, "짓").if_not_spaced()
    .msg("'섬뜩'이 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_언뜻").rank(2)
    .tag_form(Tag.감탄사, "어")
    .tag_form(Tag.보조사, "ᆫ")
    .tag_form(Tag.의존명사, "듯").if_not_spaced()
    .tag_form(Tag.동사, "보").context()
    .msg("'언뜻'의 오타가 아닌가요? '얼어 있는 듯'의 의미라면 '언 듯'으로 띄어 써야 합니다.").build(),

    *rule().id("REP_MAG_때마침")
    .tag_form(Tag.일반부사, "때마칭")
    .msg("'때마침'의 오타가 아닌가요?").build(),

    *rule().id("REP_MAJ_그러므로")
    .tag_form(Tag.접속부사, "그려므로")
    .msg("'그러므로'의 오타가 아닌가요?").build(),

    *rule().id("REP_MAG_최대한")
    .tag_form(Tag.일반부사, "쵀대한")
    .msg("'최대한'이 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_자유로이")
    .form("자유로")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.연결어미, "히")
    .msg("'자유로이'가 올바른 표현입니다.").build(),

    *rule().id("REP_XSV_화")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "되").context()
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .msg("'{dform[0]}화'의 오타가 아닌가요?").build(),

    *rule().id("REP_XR_떠들썩")
    .tag_form(Tag.어근, "떠들석")
    .msg("'떠들썩'이 올바른 표현입니다.").build(),

    *rule().id("REP_MAG_다행히")
    .tag_form(Tag.일반부사, "다행이")
    .msg("'다행히'가 올바른 표현입니다.").build(),
]

_REP_VERBS = [
    *rule().id("REP_처박히다")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "박히")
    .msg('\'처merge(({dform[2]}, {dtag[2]}), ("다", "종결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("REP_처박다").rank(2)
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "박")
    .msg("'부딪치다'의 의미라면 '처박다'가 올바른 표현입니다. '쳐서 박다'라면 '쳐 박다'로 띄어 써 주세요.").build(),
    
    *rule().id("REP_매달리다")
    .tag_form(Tag.동사, "메달리")
    .msg("'매달리다'의 오타가 아닌가요?").build(),

    *rule().id("REP_찌푸리다")
    .tag_form(Tag.동사, "찌뿌리")
    .msg("'찌푸리다'가 올바른 표현입니다.").build(),

    *rule().id("REP_뒤집다")
    .tag_form(Tag.일반명사, "뒤")
    .tag_form(Tag.동사, "짚").if_not_spaced()
    .msg("'뒤집다'의 오타가 아닌가요?").build(),

    *rule().id("REP_갖다 놓다")
    .tag_form(Tag.동사, "가")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "다")
    .AND(tags({Tag.동사, Tag.보조용언}), form("놓")).context().if_spaced()
    .msg("'갖다'의 오타가 아닌가요?").build(),

    *rule().id("REP_통틀다")
    .tag_form(Tag.동사, "통들")
    .msg("'통틀다'의 오타가 아닌가요?").build(),

    *rule().id("REP_낮추다")
    .tag_form(Tag.동사, "낯추")
    .msg("'낮추다'가 올바른 표현입니다.").build(),

    *rule().id("REP_건네다")
    .tag_form(Tag.동사, "건내")
    .msg("'건네다'의 오타가 아닌가요?").build(),

    *rule().id("REP_켜다_1")
    .AND(tag(Tag.일반명사), forms(켜다_TARGETS)).context()
    .tag_form(Tag.명사파생접미사, "들").opt().context()
    .tags({Tag.보조사}).opt().context()
    .tag_form(Tag.동사, "키")
    .any()
    .msg("'merge((\"켜\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("REP_켜다_2")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "키")
    .any()
    .msg("'merge((\"켜\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_켜다_3")
    .tag(Tag.동사).context()
    .tag(Tag.선어말어미).context()
    .tag(Tag.연결어미).context()
    .tag_form(Tag.동사, "키")
    .msg("'켜다'가 올바른 표현입니다.").build(),

    *rule().id("REP_켜다_3_1").rank(2)
    .tag(Tag.동사).context()
    .tag(Tag.선어말어미).context()
    .tag_form(Tag.연결어미, "다").context()
    .tag_form(Tag.동사, "켜")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하")
    .tag_form(Tag.명사형전성어미, "기")
    .msg("'켜기'의 오타가 아닌가요?").build(),

    *rule().id("REP_켜다_4")
    .tag_form(Tag.일반명사, "킬")
    .tag_form(Tag.연결어미, "려고")
    .msg("'켜려고'가 올바른 표현입니다.").build(),

    *rule().id("REP_부치다")
    .AND(tag(Tag.일반명사), forms(부치다_TARGETS)).context()
    .tags({Tag.부사격조사, Tag.목적격조사}).context()
    .tag_form(Tag.동사, "붙이")
    .msg("'부치다'가 올바른 표현입니다.").build(),

    *rule().id("REP_깨닫다")
    .AND(tag(Tag.동사), forms({"깨닿", "깨닳"}))
    .msg("'깨닫다'가 올바른 표현입니다.").build(),

    *rule().id("REP_내팽개치다")
    .tag_form(Tag.동사, "내팽겨치")
    .msg("'내팽개치다'가 올바른 표현입니다.").build(),

    *rule().id("REP_비치다")
    .tag_form(Tag.일반명사, "얼굴").context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "비추")
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "가").context()
    .msg("'비치다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_밤을 새다")
    .tag_form(Tag.일반명사, "밤").context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "새")
    .NOT(tag_form(Tag.연결어미, "도록")).context()
    .msg("'밤을 새우다'가 올바른 표현입니다.").build(),

    *rule().id("REP_없에다")
    .tag_form(Tag.동사, "없에")
    .msg("'없애다'의 오타가 아닌가요?").build(),

    *rule().id("REP_가르치다_or_가리키다")
    .tag_form(Tag.동사, "가르키")
    .any()
    .msg("'merge((\"가르치\", \"동사\"), ({dform[1]}, {dtag[1]}))' 혹은 'merge((\"가리키\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_널찍하다")
    .tag_form(Tag.어근, "넓직")
    .msg("'널찍하다'가 올바른 표현입니다.").build(),

    *rule().id("REP_널따랗다")
    .tag_form(Tag.형용사규칙활용, "넓다랗")
    .msg("'널따랗다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_꺼메지다_or_까매지다")
    .tag_form(Tag.동사, "꺼매지")
    .msg("'까맣게 되다의 의미로'는 '거메지다/까매지다'가 올바른 표현입니다.").build(),

    *rule().id("REP_메마르다")
    .tag_form(Tag.동사, "매마르")
    .msg("'메마르다'의 오타가 아닌가요?").build(),

    *rule().id("REP_캥기다")
    .tag_form(Tag.동사, "캥기")
    .msg("'켕기다'가 올바른 표현입니다.").build(),

    *rule().id("REP_띄다_1")
    .tag_form(Tag.동사, "띄이")
    .any()
    .msg('\'merge(("띄", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_띄다_2")
    .tag_form(Tag.동사, "띄")
    .tag_form(Tag.동사, "이").if_not_spaced()
    .any()
    .msg('\'merge(("띄", "동사"), ({dform[2]}, {dtag[2]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_눈에 띄다")
    .tag_form(Tag.일반명사, "눈").context()
    .any().context()
    .tag_form(Tag.동사, "띠")
    .msg("'눈에 띄다'가 올바른 표현입니다.").build(),

    *rule().id("REP_띠다")
    .AND(tag(Tag.일반명사), forms(색상_NOUNS | 띠다_TARGETS)).context()
    .tag(Tag.여는부호).opt().context()
    .NOT(tag(Tag.일반명사)).opt().context()
    .tag(Tag.닫는부호).opt().context()
    .NOT(tag(Tag.일반명사)).opt().context()
    .AND(tag(Tag.동사), forms({"띄", "띄우", "띠우", "뛰"}))
    .msg("'{form[0]}batchim(\"을\", \"를\") 띠다'가 올바른 표현입니다.").build(),

    *rule().id("REP_띠다_2")
    .AND(tag(Tag.일반명사), forms({"웃음"})).context()
    .any().opt().context()
    .AND(tag(Tag.동사), forms({"띄", "띄우", "띠우"}))
    .msg("'{form[0]}batchim(\"을\", \"를\") 띠다'가 올바른 표현입니다.").build(),

    *rule().id("REP_띠다_2")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.명사파생접미사, "성").context()
    .any().opt().context()
    .AND(tag(Tag.동사), forms({"띄", "띄우", "띠우"}))
    .msg("'띠다'가 올바른 표현입니다.")
    .detail("'성질을 가지다'의 의미로는 '띠다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_부딪히다")
    .tag_form(Tag.동사, "부딛히")
    .any()
    .msg('\'merge(("부딪치", "동사"), ({dform[1]}, {dtag[1]}))\' 또는 \'merge(("부딪히", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_부딪치다")
    .AND(tag(Tag.동사), forms({"부딫치", "부딧치"}))
    .msg("'부딪치다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_우려먹다")
    .tag_form(Tag.동사, "울궈먹")
    .msg("'우려먹다'가 올바른 표현입니다.").build(),

    *rule().id("REP_묻히다")
    .tag_form(Tag.동사, "뭍히")
    .msg("'묻히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_파묻히다")
    .tag_form(Tag.동사, "파뭍히")
    .msg("'파묻히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_배어 나오다")
    .tag_form(Tag.동사, "베어나오")
    .msg("'배어 나오다'가 올바른 표현입니다.").build(),

    *rule().id("REP_부서지다_1")
    .tag_form(Tag.동사, "부수")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지").if_not_spaced()
    .any()
    .msg('\'merge(("부서지", "동사"), ({dform[3]}, {dtag[3]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_부서지다_2")
    .tag_form(Tag.동사, "부숴지")
    .any()
    .msg('\'merge(("부서지", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_띄워")
    .tag_form(Tag.일반부사, "동동").context()
    .tag_form(Tag.동사, "띄")
    .tag_form(Tag.연결어미, "어")
    .msg("'띄워'가 올바른 표현입니다.").build(),

    *rule().id("REP_기지개_켜다")
    .tag_form(Tag.일반명사, "기지개").context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .AND(tag(Tag.동사), forms({"피", "펴"}))
    .msg("기지개를 '켜다'가 올바른 표현입니다").build(),

    *rule().id("REP_말려죽이다")
    .tag_form(Tag.동사, "마르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "죽이")
    .msg("'말라죽다' 또는 '말려죽이다'의 오타가 아닌가요?").build(),

    *rule().id("REP_대명사_바라다")
    .tags({Tag.고유명사, Tag.대명사, Tag.의존명사, Tag.명사파생접미사}).context()
    .tag(Tag.주격조사).context()
    .tag_form(Tag.동사, "바래")
    .msg("'원하다'의 의미로는 '바라다'가 올바른 표현입니다.").build(),

    *rule().id("REP_~를_바라다")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "바래")
    .tag_form(Tag.선어말어미, "었")
    .msg("'원하다'의 의미로는 '바라다'가 올바른 표현입니다.").build(),

        *rule().id("REP_~를_바라다_sup").sup(2)
        .tag_form(Tag.일반명사, "빛").context()
        .tag(Tag.목적격조사).context()
        .tag_form(Tag.동사, "바래")
        .tag_form(Tag.선어말어미, "었")
        .msg("'원하다'의 의미로는 '바라다'가 올바른 표현입니다.").build(),

    *rule().id("REP_기를_바라다")
    .tag(Tag.명사형전성어미).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "바래")
    .msg("'원하다'의 의미로는 '바라다'가 올바른 표현입니다.").build(),

    *rule().id("REP_부사_바라다")
    .AND(tag(Tag.일반부사), forms({"그토록"})).context()
    .tag_form(Tag.동사, "바래")
    .msg("'원하다'의 의미로는 '바라다'가 올바른 표현입니다.").build(),

    *rule().id("REP_바라 오다")
    .tag_form(Tag.동사, "바래")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오").context()
    .msg("'원하다'의 의미로는 '바라다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_바람_1")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하")).context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.일반명사, "바램")
    .msg("'소망'의 의미로는 '바람'이 올바른 표현입니다.").build(),

    *rule().id("REP_바람_1_1")
    .AND(tags({Tag.동사, Tag.보조용언}), form("하")).context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag_form(Tag.동사, "바래")
    .tag_form(Tag.명사형전성어미, "ᆷ")
    .msg("'소망'의 의미로는 '바람'이 올바른 표현입니다.").build(),

    *rule().id("REP_바람_2")
    .tag_form(Tag.일반명사, "바램")
    .tag_form(Tag.보격조사, "이").context()
    .tag_form(Tag.동사, "되").context()
    .msg("'소망'의 의미로는 '바람'이 올바른 표현입니다.").build(),

    *rule().id("REP_바람_3_라는 바람이 있다")
    .tag_form(Tag.연결어미, "라는").context()
    .tag_form(Tag.일반명사, "바램")
    .tag_form(Tag.주격조사, "이").context()
    .tag_form(Tag.형용사, "있").context()
    .msg("'소망'의 의미로는 '바람'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_메다")
    .AND(tag(Tag.일반명사), forms({"총대", "가방", "배낭"})).context()
    .tags({Tag.주격조사, Tag.목적격조사, Tag.보조사}).opt().context()
    .tag_form(Tag.동사, "매")
    .msg("'{form[0]}batchim(\"을\", \"를\") 메다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_눈독 들이다")
    .tag_form(Tag.일반명사, "눈독").context()
    .tag_form(Tag.동사, "드리")
    .msg("'눈독 들이다'가 올바른 표현입니다.").build(),

    *rule().id("REP_눌어붙다_1") # '붙다' 띄어 쓰라고 하는 오검출 방지용
    .AND(tag(Tag.동사), forms({"눌러붙", "늘어붙"}))
    .msg("'눌어붙다'가 올바른 표현입니다.").build(),

    *rule().id("REP_눌어붙다_2")
    .tag_form(Tag.동사, "누르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "붙")
    .msg("'눌어붙다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_눌어붙다_3")
    .tag_form(Tag.동사, "늘")
    .tag_form(Tag.연결어미, "러")
    .tag_form(Tag.동사, "붙")
    .msg("'눌어붙다'가 올바른 표현입니다.").build(),

    *rule().id("REP_헤매다_1")
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "매")
    .msg("'헤매다'가 올바른 표현입니다.")
    .build(),

    *rule().id("REP_헤매다_2")
    .tag_form(Tag.동사, "해매")
    .msg("'헤매다'의 오타가 아닌가요?").build(),

    *rule().id("REP_헤매다_3")
    .tag_form(Tag.동사, "해매이")
    .msg("'헤매다'의 오타가 아닌가요? 또한, '헤매다'에는 '-이-'가 결합할 수 없습니다.").build(),

    *rule().id("REP_헤매다_4")
    .tag_form(Tag.동사, "헤메")
    .msg("'헤매다'가 올바른 표현입니다.").build(),

    *rule().id("REP_헤매다_5")
    .tag_form(Tag.고유명사, "해매")
    .tag_form(Tag.보조사, "는").context()
    .msg("'헤매는'의 오타가 아닌가요?").build(),

    *rule().id("REP_없앨_1")
    .tag_form(Tag.일반명사, "업앨")
    .msg("'없앨'의 오타가 아닌가요?").build(),  

    *rule().id("REP_없애")
    .tag_form(Tag.동사불규칙활용, "업")
    .tag_form(Tag.종결어미, "애")
    .msg("'없애다'의 오타가 아닌가요?").build(),

    *rule().id("REP_겹치다")
    .tag_form(Tag.동사, "곂치")
    .msg("'겹치다'의 오타가 아닌가요?").build(),

    *rule().id("REP_같히다")
    .tag_form(Tag.동사, "같히")
    .msg("'갇히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_쳐지다")
    .AND(tag(Tag.일반부사), forms({"축", "너무"})).context()
    .tag_form(Tag.동사, "쳐지")
    .msg("'늘어지다'의 의미로는 '처지다'가 올바른 표현입니다.").build(),

    *rule().id("REP_맞닥뜨리다")
    .AND(tag(Tag.동사), forms({"맞딱뜨리", "맞딱드리"}))
    .msg("'맞닥뜨리다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_짓밟다")
    .tag_form(Tag.동사, "짖")
    .tag_form(Tag.동사, "밟")
    .msg("'짓밟다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_몰아붙이다")
    .tag_form(Tag.동사, "몰아붙히")
    .msg("'몰아붙이다'가 올바른 표현입니다.").build(),

    *rule().id("REP_몰아붙이다_2")
    .tag_form(Tag.동사, "몰")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "부치")
    .msg("'몰아붙이다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_재미있다")
    .tag_form(Tag.일반명사, "제미")
    .tag_form(Tag.동사, "있")
    .msg("'재미있다'의 오타가 아닌가요?").build(), 
    
    *rule().id("REP_쩨쩨하다")
    .tag_form(Tag.형용사, "째째하")
    .msg("'쩨쩨하다'가 올바른 표현입니다.").build(),

    *rule().id("REP_수군거리다")
    .tag_form(Tag.동사, "수근거리")
    .msg("'수군거리다'가 올바른 표현입니다.").build(),

    *rule().id("REP_수군거리다_2").rank(2)
    .tag_form(Tag.어근, "수근")
    .tag_form(Tag.동사, "걸리")
    .msg("'수군거리다'가 올바른 표현입니다.").build(),

    *rule().id("REP_맞히다_1")
    .AND(tag(Tag.일반명사), forms(맞히다_TARGETS)).context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "맞추")
    .msg("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다.").build(),

        *rule().id("REP_맞히다_1_SUP").sup(2)
        .AND(tag(Tag.일반명사), forms(맞히다_TARGETS)).context()
        .any().opt().context()
        .any().opt().context()
        .any().opt().context()
        .any().opt().context()
        .tag_form(Tag.동사, "맞추")
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.보조용언, "지").context()
        .tag_form(Tag.관형사형전성어미, "ᆫ").context().build(),

        *rule().id("REP_맞히다_1_SUP_2").sup(2)
        .tag_form(Tag.부사격조사, "에").context()
        .tag_form(Tag.동사, "맞추")
        .tag_form(Tag.연결어미, "어").context().build(),

        *rule().id("REP_맞히다_1_SUP_3").sup(2)
        .tag_form(Tag.동사, "돌리").context()
        .tag_form(Tag.연결어미, "어").context()
        .tag_form(Tag.동사, "맞추").build(),
    
    *rule().id("REP_맞히다_2")
    .tag_form(Tag.동사, "맞추")
    .any().opt().context()
    .any().opt().context()
    .any().opt().context()
    .AND(tag(Tag.일반명사), forms(맞히다_TARGETS)).context()
    .NOT(tag_form(Tag.일반부사, "없이")).context()
    .msg("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다.").build(),
    
        *rule().id("REP_맞히다_2_SUP").sup(2)
        .tag_form(Tag.일반명사, "퍼즐").context()
        .tag(Tag.목적격조사).context()
        .tag_form(Tag.동사, "맞추").build(),

    *rule().id("REP_맞히다_3")
    .tag_form(Tag.일반명사, "빈칸").context()
    .tag_form(Tag.부사격조사, "에").context()
    .any().context()
    .any().context()
    .any().opt().context()
    .tag_form(Tag.목적격조사, "를").context()
    .tag(Tag.일반부사).opt().context()
    .tag_form(Tag.동사, "맞추")
    .msg("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_맞히다_4")
    .tag(Tag.숫자).context()
    .tags({Tag.일반명사, Tag.의존명사, Tag.알파벳}).context()
    .tag_form(Tag.일반명사, "밖").context()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.형용사, "있").context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .tag(Tag.일반명사).context()
    .tag(Tag.명사파생접미사).opt().context()
    .tags(TagGroup.조사).opt().context()
    .tag_form(Tag.동사, "맞추")
    .msg("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_맞히다_or_맞추다")
    .tag_form(Tag.동사, "맞")
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .msg("'맞춰' 혹은 '맞혀'의 오타가 아닌가요?")
    .detail("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다. '대조해 보다', '퍼즐을 맞추다' 등의 의미인 경우, '맞추다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_맞히다_or_맞추다_2")
    .tag_form(Tag.동사, "맞")
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'맞히는' 혹은 '맞추는'의 오타가 아닌가요?")
    .detail("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다. '대조해 보다', '퍼즐을 맞추다' 등의 의미인 경우, '맞추다'가 올바른 표현입니다.").build(),

    *rule().id("REP_맞히다_or_맞추다_3")
    .tag_form(Tag.동사, "마추")
    .msg("'맞히다' 혹은 '맞추다'의 오타가 아닌가요?")
    .detail("'문제에 대한 답' 또는 '목표물'을 지칭하는 경우, '맞히다'가 올바른 표현입니다. '대조해 보다', '퍼즐을 맞추다' 등의 의미인 경우, '맞추다'가 올바른 표현입니다.").build(),

    *rule().id("REP_빗맞히다")
    .tag_form(Tag.동사, "빗맞추")
    .msg("'빗맞히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_빗맞히다_2")
    .tag_form(Tag.일반명사, "빚")
    .tag_form(Tag.동사, "맞추").if_not_spaced()
    .msg("'빗맞히다'의 오타가 아닌가요?").build(),

    *rule().id("REP_내로라하다")
    .tag_form(Tag.어근, "내노라")
    .msg("'내로라하다'가 올바른 표현입니다.").build(),

    *rule().id("REP_욱여넣다")
    .tag_form(Tag.동사, "우겨넣")
    .msg("'욱여넣다'가 올바른 표현입니다.").build(),

    *rule().id("REP_욱여넣다_2").rank(2)
    .tag_form(Tag.동사, "우기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "넣")
    .msg("'욱여넣다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_올바르다")
    .tag_form(Tag.형용사, "옳")
    .tag_form(Tag.형용사, "바르")
    .msg("'올바르다'의 오타가 아닌가요?").build(),   
        
    *rule().id("REP_실낱같다_1")
    .tag_form(Tag.형용사, "실날같")
    .msg("'실낱같다'이 올바른 표현입니다.").build(),
   
    *rule().id("REP_실낱같다_2")
    .tag_form(Tag.일반명사, "실날")
    .tag_form(Tag.형용사, "같")
    .msg("'실낱같다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_뒤처지다")
    .tag_form(Tag.동사, "뒤쳐지")
    .msg("'뒤처지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_뒤처지다_2").rank(2)
    .tag_form(Tag.일반명사, "뒷")
    .tag_form(Tag.동사, "쳐지")
    .msg("'뒤처지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_기다랗다")
    .tag_form(Tag.형용사규칙활용, "길다랗")
    .any()
    .msg('\'merge(("기다랗", "형용사규칙활용"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_예스럽다")
    .tag_form(Tag.관형사, "옛")
    .tag_form(Tag.형용사파생접미사규칙활용, "스럽")
    .msg("'예스럽다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_지껄이다_1")
    .tag_form(Tag.동사, "짓껄이")
    .msg("'지껄이다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_지껄이다_2")
    .tag_form(Tag.동사, "지꺼리")
    .msg("'지껄이다'의 오타가 아닌가요?")
    .build(),
    
    *rule().id("REP_추스르다")
    .tag_form(Tag.동사, "추스리")
    .any()
    .msg("'merge((\"추스르\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("REP_쭈그리다")
    .tag_form(Tag.동사, "쭈구리")
    .any()
    .msg("'merge((\"쭈그리\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("REP_멋쩍다")
    .tag_form(Tag.동사, "멎")
    .AND(tags({Tag.형용사파생접미사, Tag.일반부사}), form("쩍")).if_not_spaced()
    .msg("'멋쩍다'가 올바른 표기입니다.").build(),

    *rule().id("REP_메꾸다")
    .tag_form(Tag.동사, "매꾸")
    .msg("'메꾸다'가 올바른 표현입니다.").build(),

    *rule().id("REP_메우다")
    .tag_form(Tag.일반부사, "매우")
    .tags({Tag.연결어미, Tag.관형사형전성어미, Tag.종결어미, Tag.선어말어미})
    .msg("'merge((\"메우\", \"동사\"), ({dform[1]}, {dtag[1]}))'의 오타가 아닌가요?").build(),

    *rule().id("REP_갖히다")
    .tag_form(Tag.동사, "갖히")
    .msg("'갇히다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_적합하다")
    .tag_form(Tag.일반명사, "적함")
    .tag_form(Tag.형용사파생접미사, "하").if_not_spaced()
    .msg("'적합하다'의 오타가 아닌가요?").build(),

    *rule().id("REP_꼬다")
    .NOT(form("아니")).context()
    .tag_form(Tag.동사, "꼬오")
    .tag(Tag.연결어미)
    .msg('\'merge(("꼬", "동사"), ({dform[1]}, "연결어미"))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_끄떡없다")
    .form("끄덕")
    .form("없")
    .msg("'끄떡없다'의 오타가 아닌가요?").build(),

    *rule().id("REP_시뻘게지다")
    .tag_form(Tag.동사, "시뻘개지")
    .msg("'시뻘게지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_꽂다")
    .tag_form(Tag.동사, "꽃히")
    .msg("'꽂히다'의 오타가 아닌가요?").build(),

    *rule().id("REP_열띠다")
    .tag_form(Tag.일반명사, "열")
    .tag_form(Tag.동사, "띄")
    .any()
    .msg("'merge((\"열띠\", \"형용사\"), ({dform[2]}, {dtag[2]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("REP_둘러싸이다")
    .tag_form(Tag.동사, "두르")
    .tag(Tag.연결어미)
    .tag_form(Tag.동사, "쌓이")
    .msg("'둘러싸이다'가 올바른 표현입니다.").build(),

    *rule().id("REP_둘러싸이다_2")
    .tag(Tag.부사격조사).context()
    .tag_form(Tag.동사, "둘리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "싸이")
    .msg("'둘러싸이다'의 오타가 아닌가요?").build(),

    *rule().id("REP_세다_색상")
    .AND(tag(Tag.형용사규칙활용), forms({"하얗", "허옇", "새하얗"})).context()
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.동사, "새")
    .msg("'희어지다'의 의미로는 '세다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_세다_강하다")
    .tag_form(Tag.형용사, "쎄")
    .msg("'세다'가 올바른 표현입니다.").build(),

    *rule().id("REP_세다_강하다_2")
    .tag(Tag.일반부사).context()
    .tag_form(Tag.형용사, "쌔")
    .msg("'세다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_세다_강하다_2_2")
    .tag(Tag.관형사).context()
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .tag(Tag.주격조사).context()
    .tag_form(Tag.형용사, "쌔")
    .msg("'세다'가 올바른 표현입니다.").build(),

    *rule().id("REP_세다_강하다_2_3")
    .tag_form(Tag.일반명사, "힘").context()
    .tag_form(Tag.형용사, "쌔").if_not_spaced()
    .msg("'힘세다'가 올바른 표현입니다.").build(),

    *rule().id("REP_세다_강하다_2_4")
    .tag_form(Tag.일반명사, "힘").context()
    .form("쌘").if_not_spaced()
    .msg("'힘센'이 올바른 표현입니다.").build(),

    *rule().id("REP_세다_금액")
    .AND(tag(Tag.일반명사), forms({"돈", "액수"})).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "새")
    .msg("'세다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_쓰러뜨리다")
    .tag_form(Tag.동사, "쓰려뜨리")
    .msg("'쓰러뜨리다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_쓰러트리다")
    .tag_form(Tag.동사, "쓰려트리")
    .msg("'쓰러트리다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_사그라들다")
    .tag_form(Tag.동사, "사그러드")
    .msg("'사그라들다'가 올바른 표현입니다.").build(),

    *rule().id("REP_맡기다")
    .tag_form(Tag.동사, "맞기")
    .msg("'맡기다'가 올바른 표현입니다.").build(),

    *rule().id("REP_날아다니다")
    .tag_form(Tag.동사, "날라다니")
    .msg("'날아다니다'가 올바른 표현입니다.").build(),

    *rule().id("REP_튕기다")
    .tag_form(Tag.동사, "팅기")
    .msg("'튕기다'가 올바른 표현입니다.").build(),

    *rule().id("REP_튕기다_2")
    .tag_form(Tag.동사, "튕귀")
    .msg("'튕기다'가 올바른 표현입니다.").build(),

    *rule().id("REP_다르다_1")
    .tag_form(Tag.보조사, "마다").context()
    .tag_form(Tag.동사, "틀리")
    .msg("'다르다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_알아맞히다")
    .tag_form(Tag.동사, "알아맞추")
    .msg("'알아맞히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_알아맞히다_2").rank(2)
    .tag_form(Tag.동사, "알")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "맞추")
    .msg("'알아맞히다'가 올바른 표현입니다.").build(),

    *rule().id("REP_날아가다")
    .tag_form(Tag.동사, "날라가")
    .msg("'날아가다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_건드리다_1_건들리다")
    .tag_form(Tag.동사, "건들리")
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "못하").context()
    .msg("'건드리지'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_건드리다_2_건들이다")
    .tag_form(Tag.동사, "건들이")
    .any()
    .msg("'merge((\"건드리\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_일그러지다")
    .tag_form(Tag.동사, "일그려지")
    .any()
    .msg("'merge((\"일그러지\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_풀려나다_1")
    .tag_form(Tag.동사, "풀")
    .tag_form(Tag.연결어미, "러")
    .tag_form(Tag.동사, "나")
    .tag_form(Tag.명사형전성어미, "기").context()
    .msg("'풀려나다'의 오타가 아닌가요?").build(),

    *rule().id("REP_풀려나다_2")
    .tag_form(Tag.일반명사, "풀러")
    .tag_form(Tag.동사, "나")
    .tag_form(Tag.명사형전성어미, "기").context()
    .msg("'풀려나다'의 오타가 아닌가요?").build(),

    *rule().id("REP_제치다")
    .AND(tag(Tag.동사), forms({"제끼", "재끼"}))
    .any()
    .msg("'merge((\"제치\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_재끼다").rank(2)
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .AND(tag(Tag.보조용언), forms({"제끼"}))
    .any()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"어\", \"연결어미\")) merge((\"젖히\", \"동사\"), ({dform[3]}, {dtag[3]}))' 또는 'merge(({dform[0]}, {dtag[0]}), (\"어\", \"연결어미\")) merge((\"재끼\", \"보조용언\"), ({dform[3]}, {dtag[3]}))'batchim(\"이\", \"가\") 올바른 표현입니다.")
    .detail("'젖히다'는 '막힘없이 하다', '제치다'는 '앞지르다'의 의미입니다.").build(),

    *rule().id("REP_휘둥그레지다")
    .AND(tag(Tag.동사), forms({"휘둥그래지", "휘동그레지", "휘동그래지"}))
    .msg("'휘둥그레지다'가 올바른 표현입니다.").build(),

    *rule().id("REP_듯하다")
    .AND(tag(Tag.관형사형전성어미), forms({"은", "는", "ᆫ"})).context()
    .tag_form(Tag.일반명사, "뜻")
    .AND(tags({Tag.동사파생접미사, Tag.형용사파생접미사}), form("하"))
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'듯한'의 오타가 아닌가요?").build(),

    *rule().id("REP_흘러나오다")
    .tag_form(Tag.동사, "흘려나오")
    .msg("'흘러나오다'의 오타가 아닌가요?").build(),

    *rule().id("REP_쥐여살다").rank(2)
    .tag_form(Tag.동사, "쥐")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "살")
    .msg("'쥐여살다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_내세우다")
    .tag_form(Tag.동사, "내새우")
    .msg("'내세우다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_쳐다보다")
    .tag_form(Tag.동사, "처다보")
    .msg("'쳐다보다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_자르다")
    .tag_form(Tag.동사, "짜르")
    .any()
    .msg("'merge((\"자르\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("REP_터지다")
    .tag_form(Tag.동사, "텨지")
    .msg("'터지다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_얻어터지다")
    .tag_form(Tag.동사, "얻어텨지")
    .msg("'얻어터지다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_낯설다")
    .tag_form(Tag.형용사, "낮설")
    .msg("'낯설다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_드러내다")
    .forms({"정체", "두각"}).context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "들어내")
    .msg("'{form[0]}batchim(\"을\", \"를\") 드러내다'가 올바른 표현입니다.").build(),

    *rule().id("REP_드러내다_두각")
    .tag_form(Tag.관형사, "두").context()
    .tag_form(Tag.일반명사, "각").if_not_spaced().context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "들어내")
    .msg("'두각을 드러내다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_뺏기다")
    .tag_form(Tag.동사, "뺐기")
    .msg("'뺏기다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_처하다")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "쳐하")
    .msg("'처하다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_질펀하다")
    .tag_form(Tag.어근, "질펀")
    .tag_form(Tag.동사, "나")
    .msg("'질펀하다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_새어 나가다")
    .tag(Tag.주격조사).context()
    .tag_form(Tag.동사, "세")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나가")
    .msg("'새어 나가다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_걸맞다")
    .tag_form(Tag.동사, "걸맞추")
    .msg("'걸맞게 하다'의 잘못이 아닌가요? '걸맞추다'라는 단어는 존재하지 않습니다.").build(),
    
    *rule().id("REP_불러들이다")
    .tag_form(Tag.동사, "불려들")
    .tag_form(Tag.연결어미, "어")
    .msg("'불러들여'의 오타가 아닌가요?").build(),

    *rule().id("REP_짜깁다")
    .tag_form(Tag.동사불규칙활용, "짜집")
    .any()
    .msg('\'merge(("짜깁", "동사불규칙활용"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_꽂히다")
    .tag_form(Tag.동사, "꽂이")
    .any()
    .msg('\'merge(("꽂히", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_조그마하다")
    .tag_form(Tag.형용사, "조그만하")
    .any()
    .msg('\'merge(("조그마", "어근"), ("하", "형용사파생접미사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_데리다")
    .tag_form(Tag.동사, "대리")
    .any()
    .msg('\'merge(("데리", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    # kiwi가 보정을 해 버려서 검출이 불가능
    # *rule().id("REP_바뀌다")
    # .tag_form(Tag.동사, "바끼")
    # .any()
    # .msg('\'merge(("바뀌", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_안 OO다")
    .tag_form(Tag.보조용언, "않")
    .tags(TagGroup.용언)
    .msg('\'안 merge(({dform[1]}, {dtag[1]}), ("다", "종결어미"))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_졸리다")
    .tag_form(Tag.형용사규칙활용, "졸립")
    .any()
    .msg('\'merge(("졸리", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_떼 가다").rank(2)
    .tag_form(Tag.부사격조사, "에서").context()
    .tag_form(Tag.일반명사, "때")
    .AND(tags({Tag.동사, Tag.주격조사}), form("가")).if_not_spaced()
    .tags({Tag.관형사형전성어미, Tag.연결어미, Tag.선어말어미, Tag.종결어미, Tag.보조사}).context()
    .msg("'떼 가다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_꺾다")
    .tag_form(Tag.일반부사, "꺽")
    .tags({Tag.연결어미, Tag.관형사형전성어미, Tag.종결어미, Tag.선어말어미})
    .msg("'merge((\"꺾\", \"동사\"), ({dform[1]}, {dtag[1]}))'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_휘젓다")
    .tag_form(Tag.동사, "휘졌")
    .any()
    .msg("'merge((\"휘젓\", \"동사규칙활용\"), ({dform[1]}, {dtag[1]}))'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_뺏다")
    .tag_form(Tag.동사, "빼")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'빼앗다'를 의도했다면 '뺏는', '빼다'를 의도했다면 '뺀'이 올바른 표현입니다.").build(),

    *rule().id("REP_뺏다_2")
    .tag_form(Tag.동사, "빼")
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.연결어미, "자")
    .msg("'뺏자'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_깨다")
    .tag_form(Tag.동사, "께")
    .any()
    .msg("'merge((\"깨\", \"동사\"), ({dform[1]}, {dtag[1]}))'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_드러나다")
    .AND(tag(Tag.일반명사), forms({"정체"})).context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사, "들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나")
    .msg("'드러나다'가 올바른 표현입니다.").build(),

    *rule().id("REP_드러나다_2")
    .tag_form(Tag.동사, "드려나")
    .msg("'드러나다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_가냘프다")
    .tag_form(Tag.형용사, "갸냘프")
    .any()
    .msg("'merge((\"가냘프\", \"형용사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_새다").rank(2)
    .tag_form(Tag.동사, "세")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "나오").context()
    .msg("'새어'의 오타가 아닌가요?").build(),

    *rule().id("REP_일으키다")
    .tag_form(Tag.동사, "이르키")
    .msg("'일으키다'가 올바른 표현입니다.").build(),

    *rule().id("REP_앓다")
    .tag_form(Tag.동사, "앎")
    .tags((TagGroup.어미))
    .msg("'merge((\"앓\", \"동사\"), ({dform[1]}, {dtag[1]}))'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_처넣다")
    .tag_form(Tag.동사, "쳐넣")
    .msg("'쳐서 넣다'인 경우, '쳐 넣다'로 띄어 써야 합니다. '마구 넣다'의 의미인 경우, '처넣다'가 올바른 표현입니다.").build(),

    *rule().id("REP_믿다")
    .tag_form(Tag.동사, "밑")
    .msg("'믿다'의 오타가 아닌가요?").build(),

    *rule().id("REP_꿰차다")
    .tag_form(Tag.일반부사, "꽤")
    .tag_form(Tag.형용사, "차").if_not_spaced()
    .msg("'꿰차다'의 오타가 아닌가요? '그럭저럭 차다'의 의미라면 '꽤 차다'로 띄어 써야 합니다.").build(),

    *rule().id("REP_처먹다").rank(2)
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "먹").if_not_spaced()
    .msg("'처먹다'가 올바른 표현입니다.").build(),

    *rule().id("REP_잘리다")
    .tag_form(Tag.동사, "짤리")
    .msg("'잘리다'가 올바른 표현입니다.").build(),

    *rule().id("REP_들르다")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "들리")
    .tag_form(Tag.연결어미, "어")
    .NOT(tag(Tag.보조용언)).context()
    .msg("'방문하다'의 의미로는 '들르다'가 올바른 표현입니다.").build(),

    *rule().id("REP_들르다_2")
    .tag(Tag.목적격조사).context()
    .tag(Tag.일반부사).context().opt()
    .tag_form(Tag.동사, "들리")
    .tag(Tag.선어말어미).opt()
    .tag_form(Tag.명사형전성어미, "기")
    .msg("'방문하다'의 의미로는 '들르다'가 올바른 표현입니다.").build(),

    *rule().id("REP_들르다_3")
    .tag_form(Tag.연결어미, "러").context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "들리")
    .msg("'방문하다'의 의미로는 '들르다'가 올바른 표현입니다.").build(),

    *rule().id("REP_들르다_4")
    .tag_form(Tag.일반부사, "잠시").context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "들리")
    .msg("'방문하다'의 의미로는 '들르다'가 올바른 표현입니다.").build(),

    *rule().id("REP_들르다_5")
    .AND(tag(Tag.일반명사), forms({"편의점", "마트", "은행"})).context()
    .tag_form(Tag.동사, "들리")
    .msg("'방문하다'의 의미로는 '들르다'가 올바른 표현입니다.").build(),

    *rule().id("REP_놀라다")
    .tag_form(Tag.일반부사, "왜").context()
    .tag_form(Tag.동사, "놀래")
    .tag(Tag.종결어미).context()
    .tag(Tag.종결부호).context()
    .msg("'놀라다'의 오타가 아닌가요? '놀래다'는 '남을 놀라게 하다'의 의미입니다.").build(),

    *rule().id("REP_베끼다")
    .tag_form(Tag.동사, "배끼")
    .msg("'베끼다'가 올바른 표현입니다.").build(),

    *rule().id("REP_돌려주다")
    .tag_form(Tag.동사, "둘리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").if_not_spaced()
    .msg("'돌려주다'의 오타가 아닌가요?").build(),

    *rule().id("REP_얼토당토않다")
    .tag_form(Tag.일반부사, "얼토당토")
    .tag_form(Tag.형용사, "없").if_not_spaced()
    .msg("'얼토당토않다'가 올바른 표현입니다.").build(),

    *rule().id("REP_피우다or치다")
    .AND(tag(Tag.일반명사), forms({"난리"})).context()
    .any().opt().context()
    .tag_form(Tag.동사, "피").if_spaced()
    .msg('\'{form[0]}batchim("을", "를") 피우다\' 또는 \'치다\'가 올바른 표현입니다.').build(),

    *rule().id("REP_힘들어하다").rank(2)
    .tag_form(Tag.일반부사, "함")
    .tag_form(Tag.동사규칙활용, "듣").if_not_spaced()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "하")
    .msg("'힘들어하다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_쑥스럽다")
    .tag_form(Tag.형용사불규칙활용, "쑥쓰럽")
    .msg("'쑥스럽다'가 올바른 표현입니다.").build(),

    *rule().id("REP_어울려")
    .form("어룰려")
    .msg("'어울려'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_드물다")
    .tag_form(Tag.형용사, "드믈")
    .msg("'드물다'의 오타가 아닌가요?").build(),

    *rule().id("REP_벌였다")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반명사, "벌")
    .tag_form(Tag.형용사, "있").if_not_spaced()
    .tag(Tag.연결어미)
    .msg("'벌였다'의 오타가 아닌가요?").build(),

    *rule().id("REP_번번하다")
    .AND(tag(Tag.일반명사), forms({"경우", "때"})).context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.형용사, "번번하")
    .msg("'번번하다'는 '멀끔하다, 번듯하다'의 의미입니다. '자주 있다'의 의미라면 '잦다' 등이 올바른 표현입니다.").build(),

    *rule().id("REP_날아오다")
    .tags({Tag.주격조사, Tag.구분부호, Tag.연결어미}).context()
    .tag_form(Tag.동사, "나르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오")
    .msg("'날아서 오다'의 의미인 경우, '날아오다'가 올바른 표현입니다.").build(),

    *rule().id("REP_날아오다_2")
    .tags({Tag.주격조사, Tag.구분부호, Tag.연결어미}).context()
    .tag_form(Tag.동사, "날라오")
    .msg("'날아서 오다'의 의미인 경우, '날아오다'가 올바른 표현입니다.").build(),

    *rule().id("REP_뛰쳐나오다")
    .tag_form(Tag.동사, "뛰처나오")
    .msg("'뛰쳐나오다'의 오타가 아닌가요?").build(),

    *rule().id("REP_뛰쳐나오다_2")
    .tag_form(Tag.동사, "튀쳐나오")
    .msg("'뛰쳐나오다'가 올바른 표현입니다.").build(),

    *rule().id("REP_뛰쳐나가다").rank(2)
    .tag_form(Tag.동사, "뛰")
    .tag_form(Tag.동사, "지")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나가").if_not_spaced()
    .msg("'뛰쳐나가다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_간지럽다")
    .tag_form(Tag.형용사규칙활용, "간지렵")
    .msg("'간지럽다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_닳다")
    .tag_form(Tag.형용사규칙활용, "쉽").context()
    .tag_form(Tag.연결어미, "게").context()
    .tag_form(Tag.동사, "달")
    .tag_form(Tag.연결어미, "ᆫ다고")
    .msg("'소모되다'의 의미인 경우, '닳는다고'가 올바른 표현입니다.").build(),

    *rule().id("REP_싸이다")
    .AND(tag(Tag.일반명사), forms({"수수께끼", "안개", "비밀"})).context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.동사, "쌓이")
    .any()
    .msg("'merge((\"싸이\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("REP_두렵다")
    .tag_form(Tag.형용사규칙활용, "두럽")
    .msg("'두렵다'의 오타가 아닌가요?").build(),

    *rule().id("REP_믿다or맞다")
    .form("밎")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .msg("'믿다' 또는 '맞다'의 오타가 아닌가요?").build(),

    *rule().id("REP_가르치다")
    .tag_form(Tag.동사, "가르지")
    .msg("'가르치다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_깎다")
    .tag_form(Tag.동사, "깍")
    .msg("'깎다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_뒤덮히다")
    .tag_form(Tag.일반명사, "뒤")
    .tag_form(Tag.동사, "덥히").if_not_spaced()
    .msg("'뒤덮히다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_당기다")
    .tag_form(Tag.동사, "땡기")
    .msg("'당기다'가 올다른 표현입니다.").build(),
    
    *rule().id("REP_치다")
    .AND(tag(Tag.연결어미), forms({"ᆫ다고", "고"})).context()
    .tag_form(Tag.일반명사, "처")
    .tag_form(Tag.보조사, "도").context()
    .msg("'쳐'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_쑤다").rank(2)
    .AND(tags({Tag.일반명사, Tag.일반부사}), form("죽")).context()
    .any().opt().context()
    .tag_form(Tag.동사, "쓰").if_spaced()
    .msg("'죽 쑤다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_떼다")
    .tag_form(Tag.동사, "때")
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "놓").context()
    .msg("'떼다'의 오타가 아닌가요?").build(),

    *rule().id("REP_떼다_2")
    .AND(tag(Tag.일반명사), forms({"글자", "시치미"})).context()
    .tag(Tag.명사파생접미사).context().opt()
    .tag(Tag.목적격조사).context().opt()
    .tag_form(Tag.동사, "때")
    .msg("'떼다'의 오타가 아닌가요?").build(),

    *rule().id("REP_떼다_3")
    .tag_form(Tag.부사격조사, "에서").context()
    .tag(Tag.일반명사).context()
    .tag_form(Tag.보조사, "만").context()
    .tag_form(Tag.동사, "때")
    .tag_form(Tag.연결어미, "고").context()
    .msg("'제거하다'의 의미라면 '떼다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_끼치다")
    .tag_form(Tag.동사, "끼지")
    .msg("'끼치다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_할퀴다")
    .tag_form(Tag.동사, "핡퀴")
    .msg("'할퀴다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_핥다")
    .tag_form(Tag.동사, "핡")
    .msg("'핥다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_애꿎다")
    .tag_form(Tag.형용사, "애꿏")
    .msg("'애꿎다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_VV_게우다")
    .tag_form(Tag.동사, "개우")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "내").context()
    .msg("'토하다'의 의미라면 '게우다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_VV_게우다_2")
    .tag_form(Tag.동사, "개우")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.명사파생접미사, "내").context()
    .msg("'토하다'의 의미라면 '게우다'가 올바른 표현입니다.").build(),

    *rule().id("REP_VV_게우다_3")
    .tag_form(Tag.동사, "개우")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.명사파생접미사, "네")
    .msg("'토하다'의 의미라면 '게워 내다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_얼버무리다")
    .tag_form(Tag.동사, "얼버부리")
    .msg("'얼버무리다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_내두르다")
    .tag_form(Tag.동사규칙활용, "내둘")
    .msg("'내두르다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_낯익다")
    .tag_form(Tag.형용사, "낮익")
    .msg("'낯익다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_대다")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.연결어미, "되")
    .msg('\'대다\'의 오타가 아닌가요?').build(),
    
    *rule().id("REP_박다")
    .tag_form(Tag.부사격조사, "에").context()
    .tag(Tag.일반명사).context()
    .tag(Tag.일반명사).opt().context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반명사, "밖")
    .tag_form(Tag.보조사, "은")
    .msg("'박은'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_미끄러지다")
    .tag_form(Tag.동사, "미끌어지")
    .msg("'미끄러지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_어루만지다")
    .tag_form(Tag.동사, "어루")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "만지")
    .msg("'어루만지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_헤쳐 나가다")
    .tag_form(Tag.동사, "해치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나가").context()
    .msg("'헤쳐'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_힘입다")
    .tag_form(Tag.일반명사, "힙")
    .tag_form(Tag.동사불규칙활용, "입")
    .msg("'힘입다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_부수다")
    .tag_form(Tag.동사, "부시")
    .tags({Tag.연결어미, Tag.종결어미, Tag.관형사형전성어미, Tag.선어말어미})
    .msg('\'파괴하다\'의 의미라면 \'merge(("부수", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_부수다_2")
    .tag(Tag.부사격조사).context()
    .tag_form(Tag.형용사, "부시")
    .tags({Tag.연결어미, Tag.종결어미, Tag.관형사형전성어미, Tag.선어말어미})
    .msg('\'merge(("부수", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_부수다_2_2")
    .tag_form(Tag.일반부사, "다시").context()
    .tag_form(Tag.형용사, "부시")
    .tags({Tag.연결어미, Tag.종결어미, Tag.관형사형전성어미, Tag.선어말어미})
    .msg('\'merge(("부수", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_부수다_2_3")
    .AND(tag(Tag.연결어미), forms({"어", "며"})).context()
    .tag_form(Tag.형용사, "부시")
    .tags({Tag.연결어미, Tag.종결어미, Tag.관형사형전성어미, Tag.선어말어미})
    .msg('\'merge(("부수", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("REP_부수다_3")
    .tag_form(Tag.동사, "뿌시")
    .tags({Tag.연결어미, Tag.종결어미, Tag.관형사형전성어미, Tag.선어말어미})
    .msg('\'merge(("부수", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("REP_부수다_4")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반명사, "부서")
    .tag_form(Tag.보조용언, "버리").if_not_spaced()
    .msg("'부숴 버리다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_빠져들다")
    .tag_form(Tag.동사, "빠저들")
    .msg("'빠져들다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_찢다")
    .tag_form(Tag.동사불규칙활용, "찟")
    .msg("'찢다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_찢어발기다").rank(2)
    .tag_form(Tag.동사불규칙활용, "찟")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "발기")
    .msg("'찢어발기다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_낫다")
    .tag_form(Tag.부사격조사, "보다").context()
    .tag(Tag.보조사).opt()
    .tag_form(Tag.동사, "낳")
    .tag(Tag.종결어미)
    .msg("'merge((\"낫\", \"형용사규칙활용\"), ({dform[1]}, {dtag[1]}))'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_에워싸다")
    .tag_form(Tag.동사, "애워싸")
    .msg("'에워싸다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_에워싸이다")
    .tag_form(Tag.동사, "애워싸이")
    .msg("'에워싸이다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_배다")
    .AND(tag(Tag.일반명사), forms({"냄새"})).context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.동사, "베")
    .msg("{form[0]}batchim(\"이\", \"가\") '배다'가 올바른 표현입니다.").build(),

    *rule().id("REP_가려지다")
    .tag_form(Tag.동사, "가")
    .tag_form(Tag.연결어미, "러")
    .tag_form(Tag.보조용언, "지")
    .tag_form(Tag.연결어미, "어")
    .msg("'가려져'의 오타가 아닌가요?").build(),

    *rule().id("REP_나지막하다")
    .tag_form(Tag.형용사, "나즈막하")
    .msg("'나지막하다'가 올바른 표현입니다.").build(),

    *rule().id("REP_거머쥐다")
    .tag_form(Tag.동사, "거뭐지")
    .msg("'거머쥐다'의 오타가 아닌가요?").build(),

    *rule().id("REP_가라앉다")
    .tag_form(Tag.동사, "가")
    .tag_form(Tag.연결어미, "라")
    .tag_form(Tag.보조용언, "않").if_not_spaced()
    .msg("'가라앉다'의 오타가 아닌가요?").build(),

    *rule().id("REP_있다")
    .tag(Tag.주격조사).context()
    .tag_form(Tag.동사, "았")
    .msg("'있다'의 오타가 아닌가요?").build(),

    *rule().id("REP_발버둥치다")
    .tag_form(Tag.일반명사, "발버둥").context()
    .tag_form(Tag.일반명사, "처")
    .tag_form(Tag.동사, "보").context()
    .msg("'쳐'의 오타가 아닌가요?").build(),

    *rule().id("REP_시꺼메지다")
    .tag_form(Tag.동사, "시꺼매지")
    .msg("'시꺼메지다'가 올바른 표현입니다.").build(),

    *rule().id("REP_떼어지다")
    .tag_form(Tag.동사, "때어지")
    .msg("'떼어지다'의 오타가 아닌가요?").build(),

    *rule().id("REP_널브러지다")
    .AND(tag(Tag.동사), forms({"널부러지", "널부려지"}))
    .msg("'널브러지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_목매다")
    .tag_form(Tag.동사, "목메")
    .msg("'목매다'가 올바른 표현입니다.").build(),
        
    *rule().id("REP_쓰러지다")
    .tag_form(Tag.형용사, "쓰리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지").if_not_spaced()
    .msg("'쓰러지다'의 오타가 아닌가요?").build(),

    *rule().id("REP_언짢다")
    .tag_form(Tag.형용사, "언잖")
    .msg("'언짢다'의 오타가 아닌가요?").build(),

    *rule().id("REP_언짢다_2")
    .tag_form(Tag.감탄사, "어")
    .tag_form(Tag.보조사, "ᆫ")
    .tag_form(Tag.종결어미, "잖아")
    .msg("'언짢다'의 오타가 아닌가요?").build(),

    *rule().id("REP_걷잡다")
    .tag_form(Tag.동사불규칙활용, "겉잡")
    .tag_form(Tag.관형사형전성어미, "을").context()
    .tag_form(Tag.의존명사, "수").context()
    .OR(tag_form(Tag.일반부사, "없이"), tag_form(Tag.형용사, "없")).context()
    .msg("'억제하다'의 의미로는 '걷잡다'가 올바른 표현입니다.")
    .detail("'겉잡다'는 '어림짐작하다', '걷잡다'는 '형세를 붙들어 잡다', '마음을 진정하다'의 의미입니다.").build(),

    *rule().id("REP_훔치다").rank(2)
    .tag_form(Tag.일반명사, "홈")
    .tag_form(Tag.동사, "치").if_not_spaced()
    .msg("'훔치다'의 오타가 아닌가요?").build(),

    *rule().id("REP_덤벼들다").rank(2)
    .tag_form(Tag.일반명사, "덤버")
    .tag_form(Tag.동사, "들")
    .msg("'덤벼들다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_시켜먹다")
    .tag_form(Tag.고유명사, "시커")
    .tag_form(Tag.동사, "먹").if_not_spaced()
    .msg("'시켜 먹다' 또는 '시커멓다' 의 오타가 아닌가요?").build(),

    *rule().id("REP_불거지다")
    .AND(tag(Tag.일반명사), forms({"의혹"})).context()
    .tags({Tag.주격조사, Tag.보조사}).context()
    .tag_form(Tag.동사, "붉어지")
    .msg("'{form[0]}batchim(\"이\", \"가\") 불거지다'가 올바른 표현입니다.").build(),

    *rule().id("REP_구슬리다")
    .tag_form(Tag.동사, "구스르")
    .tags(TagGroup.어미)
    .msg('\'merge(("구슬리", "동사"), ({dform[1]}, {dtag[1]}))\'batchim(\"이\", \"가\") 올바른 표현입니다.')
    .detail("'구슬리다'가 표준어이며, '구스르다'는 잘못된 표현입니다.").build(),

    *rule().id("REP_헷갈리다")
    .tag_form(Tag.동사, "햇갈리")
    .msg("'헷갈리다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_미심쩍다")
    .tag_form(Tag.형용사, "미심찍")
    .msg("'미심쩍다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_꿰매다")
    .tag_form(Tag.동사, "꿰메")
    .msg("'꿰매다'가 올바른 표현입니다.").build(),

    *rule().id("REP_뉘우치다")
    .tag_form(Tag.동사, "늬우치")
    .msg("'뉘우치다'가 올바른 표현입니다.").build(),

    *rule().id("REP_걸다")
    .AND(tag(Tag.일반명사), forms({"츳코미"})).context()
    .tag(Tag.목적격조사).opt().context()
    .tag_form(Tag.동사규칙활용, "걷")
    .tags({Tag.연결어미, Tag.관형사형전성어미, Tag.종결어미})
    .msg('\'merge(("걸", "동사"), ({dform[1]}, {dtag[1]}))\'batchim(\"이\", \"가\") 올바른 표현입니다.').build(),

    *rule().id("REP_가져가다").rank(2)
    .tag_form(Tag.일반명사, "가저")
    .tag_form(Tag.동사, "가")
    .msg("'가져가다'의 오타가 아닌가요?").build(),

    *rule().id("REP_빗나가다")
    .tag_form(Tag.일반명사, "빚")
    .tag_form(Tag.동사, "나가").if_not_spaced()
    .msg("'빗나가다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_재빠르다")
    .tag_form(Tag.형용사, "제빠르")
    .msg("'재빠르다'의 오타가 아닌가요?").build(),

    *rule().id("REP_바치다")
    .forms({"돈", "충성"}).context()
    .any().context()
    .tag_form(Tag.동사 ,"받치")
    .msg("'{form[0]}batchim(\"을\", \"를\") 바치다'가 올바른 표현입니다.").build(),

    *rule().id("REP_옮기다")
    .AND(tag(Tag.동사), forms({"옳기", "옴기"}))
    .msg("'옮기다'의 오타가 아닌가요?").build(),

    *rule().id("REP_읊조리다")
    .tag_form(Tag.동사, "읆조리")
    .msg("'읊조리다'가 올바른 표현입니다.").build(),

    *rule().id("REP_닮다")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사, "닳")
    .tag_form(Tag.관형사형전성어미, "은")
    .any().opt().context()
    .tag(Tag.관형사형전성어미).opt().context()
    .any().opt().context()
    .AND(tag(Tag.일반명사), forms({"여자", "남자", "학생"})).context()
    .msg("'닮다'의 오타가 아닌가요?").build(),

    *rule().id("REP_뜯다")
    .tag_form(Tag.일반부사, "삥").context()
    .form("을").context()
    .tag_form(Tag.일반명사, "뜻")
    .tag_form(Tag.목적격조사, "을")
    .tag_form(Tag.의존명사, "수").context()
    .msg("'뜯을'이 올바른 표현입니다.").build(),

    *rule().id("REP_떼쓰다").rank(2)
    .AND(tag(Tag.연결어미), forms({"다고", "라고"})).context()
    .tag_form(Tag.일반명사, "때")
    .tag_form(Tag.동사, "쓰").if_not_spaced()
    .msg("'떼쓰다'가 올바른 표현입니다.").build(),

    *rule().id("REP_처맞다").rank(2)
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "맞").if_not_spaced()
    .msg("'심하게 맞다'의 의미인 경우 '처맞다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_치고받다").rank(2)
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "박")
    .msg("'싸우다'의 의미인 경우 '치고받다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_새기다")
    .tag_form(Tag.동사, "세기")
    .msg("'새기다'의 오타가 아닌가요?").build(),

    *rule().id("REP_찌르다")
    .tag_form(Tag.동사, "찔르")
    .msg("'찌르다'가 올바른 표현입니다.").build(),

    *rule().id("REP_쳐들어가다").rank(2)
    .tag_form(Tag.일반명사, "처")
    .tag_form(Tag.동사, "들어가").if_not_spaced()
    .msg("'쳐들어가다'가 올바른 표현입니다.").build(),

    *rule().id("REP_쳐들어가다_2")
    .tag_form(Tag.동사, "처들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "가")
    .msg("'쳐들어가다'가 올바른 표현입니다.").build(),

    *rule().id("REP_쳐들어오다").rank(2)
    .tag_form(Tag.일반명사, "처")
    .tag_form(Tag.동사, "들어오").if_not_spaced()
    .msg("'쳐들어오다'가 올바른 표현입니다.").build(),

    *rule().id("REP_쳐들어오다_2")
    .tag_form(Tag.동사, "처들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "오")
    .msg("'쳐들어오다'가 올바른 표현입니다.").build(),

    *rule().id("REP_빌붙다")
    .form("빌")
    .tag_form(Tag.동사, "불").if_not_spaced()
    .tag(Tag.연결어미).if_not_spaced()
    .msg("'merge((\"빌붙\", \"동사\"), ({dform[2]}, \"연결어미\"))'의 오타가 아닌가요?").build(),

    *rule().id("REP_덫붙이다").rank(2)
    .tag_form(Tag.일반명사, "덪")
    .tag_form(Tag.동사, "붙이").if_not_spaced()
    .msg("'덧붙이다'가 올바른 표현입니다.").build(),

    *rule().id("REP_훑다")
    .tag_form(Tag.동사, "훝")
    .msg("'훑다'가 올바른 표현입니다.").build(),

    *rule().id("REP_묵다")
    .forms({"하룻밤"}).context()
    .tag_form(Tag.동사, "묶")
    .msg("'묵다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_헤아리다")
    .tag_form(Tag.동사, "해아리")
    .msg("'헤아리다'의 오타가 아닌가요?").build(),

    *rule().id("REP_어쭙잖")
    .AND(tag(Tag.형용사), forms({"어줍잖", "어쭙찮", "어줍찮", "어쭙찮"}))
    .msg("'어쭙잖다'가 올바른 표현입니다.").build(),

    *rule().id("REP_박차다")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.형용사, "벅차")
    .tag_form(Tag.연결어미, "고").context()
    .msg("'박차다'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_벌게지다")
    .tag_form(Tag.동사, "벌개지")
    .msg("'벌게지다'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_저버리다")
    .tag_form(Tag.동사, "지")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "버리").if_not_spaced()
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "못하").context()
    .msg("'저버리다'의 오타가 아닌가요?").build(),
]

_REP_NNG = [
    *rule().id("REP_파투")
    .tag_form(Tag.일반명사, "파토")
    .NOT(tag_form(Tag.동사, "나")).if_not_spaced().context()
    .msg("'파투'가 올바른 표현입니다.").build(),

    *rule().id("REP_덩쿨")
    .tag_form(Tag.일반명사, "덩쿨")
    .msg("'덩굴'이 올바른 표현입니다.").build(),

    *rule().id("REP_제패")
    .tag_form(Tag.일반명사, "재패")
    .msg("'제패'가 올바른 표현입니다.").build(),

    *rule().id("REP_겉보기")
    .tag_form(Tag.일반명사, "곁")
    .tag_form(Tag.동사, "보").if_not_spaced()
    .tag_form(Tag.명사형전성어미, "기")
    .tags(TagGroup.조사).context()
    .msg("'겉보기'의 오타가 아닌가요?").build(),

    *rule().id("REP_겉보기_2")
    .tag_form(Tag.일반명사, "곁보기")
    .tags(TagGroup.조사).context()
    .msg("'겉보기'의 오타가 아닌가요?").build(),

    *rule().id("REP_증가")
    .tag_form(Tag.일반명사, "중가")
    .msg("'증가'의 오타가 아닌가요?").build(),

    *rule().id("REP_재활치료")
    .tag_form(Tag.일반명사, "재홀치료")
    .msg("'재활치료'의 오타가 아닌가요?").build(),

    *rule().id("REP_실패")
    .tag_form(Tag.일반명사, "실페")
    .msg("'실패'의 오타가 아닌가요?").build(),

    *rule().id("REP_제재")
    .AND(tag(Tag.일반명사), forms({"제제", "재재"}))
    .tags({Tag.보조사, Tag.주격조사, Tag.목적격조사}).opt().context()
    .forms({"하", "받", "당하", "들어오", "가하"}).context()
    .msg("'제재(制裁)'의 오타가 아닌가요?").build(),

    *rule().id("REP_제재_2")
    .form("재")
    .form("재")
    .tags({Tag.보조사, Tag.주격조사, Tag.목적격조사}).opt().context()
    .forms({"하", "받", "당하", "들어오", "가하"}).context()
    .msg("'제재(制裁)'의 오타가 아닌가요?").build(),

    *rule().id("REP_제재_3")
    .tag_form(Tag.일반명사, "법").context()
    .tag_form(Tag.명사파생접미사, "적").context()
    .tag_form(Tag.일반명사, "제제")
    .msg("'제재(制裁)'의 오타가 아닌가요?").build(),

    *rule().id("REP_틀림")
    .tag_form(Tag.일반명사, "틀링")
    .forms({"없", "없이"}).context()
    .msg("'틀림'의 오타가 아닌가요?").build(),

    *rule().id("REP_애벌레")
    .tag_form(Tag.일반명사, "애벌래")
    .msg("'애벌레'의 오타가 아닌가요?").build(),

    *rule().id("REP_베개")
    .tag_form(Tag.일반명사, "배게")
    .msg("'베개'의 오타가 아닌가요?").build(),

    *rule().id("REP_무릎베개")
    .tag_form(Tag.일반명사, "무릎")
    .tag_form(Tag.동사, "베").if_not_spaced()
    .tag_form(Tag.종결어미, "게")
    .msg("'무릎베개'의 오타가 아닌가요?").build(),

    *rule().id("REP_무릎베개_2")
    .tag_form(Tag.일반명사, "무릎베게")
    .msg("'무릎베개'의 오타가 아닌가요?").build(),

    *rule().id("REP_훼손")
    .tag_form(Tag.일반명사, "회손")
    .msg("'훼손'이 올바른 표현입니다.").build(),

    *rule().id("REP_승낙")
    .tag_form(Tag.일반명사, "승락")
    .msg("'승낙'이 올바른 표현입니다.").build(),

    *rule().id("REP_탑재")
    .tag_form(Tag.일반명사, "탑제")
    .msg("'탑재(搭載)'의 오타가 아닌가요?").build(),

    *rule().id("REP_껍데기")
    .forms({"달걀", "계란"}).context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "껍질")
    .msg("'{form[0]} 껍데기'가 올바른 표현입니다.").build(),

    *rule().id("REP_껍질")
    .forms({"귤"}).context()
    .any().opt().context()
    .tag_form(Tag.일반명사, "껍데기")
    .msg("'{form[0]}껍질'이 올바른 표현입니다.").build(),

    *rule().id("REP_내재")
    .tag_form(Tag.일반명사, "내제")
    .msg("'내재'의 오타가 아닌가요?").build(),

    *rule().id("REP_느낌")
    .tag_form(Tag.대명사, "느")
    .tag_form(Tag.일반명사, "김").if_not_spaced()
    .msg("'느낌'의 오타가 아닌가요?").build(),

    *rule().id("REP_개중")
    .tag_form(Tag.대명사, "걔")
    .tag_form(Tag.의존명사, "중")
    .tags(TagGroup.조사)
    .msg("'개중(個中)'이 올바른 표현입니다.").build(),

    *rule().id("REP_자국")
    .tag_form(Tag.일반명사, "자욱")
    .msg("'자국'이 올바른 표현입니다.").build(),

    *rule().id("REP_며칠")
    .tag_form(Tag.관형사, "몇")
    .tag_form(Tag.의존명사, "일")
    .msg("'며칠'이 올바른 표현입니다.").build(),

    *rule().id("REP_머릿속")
    .tag_form(Tag.일반명사, "머리")
    .tag_form(Tag.일반명사, "속")
    .msg("'머릿속'이 올바른 표현입니다.").build(),

    *rule().id("REP_뼛속").rank(2)
    .tag_form(Tag.일반명사, "뼈")
    .tag_form(Tag.일반명사, "속")
    .msg("'뼛속'이 올바른 표현입니다.").build(),

    *rule().id("REP_액채")
    .tag_form(Tag.일반명사, "액")
    .tag_form(Tag.일반명사, "채").if_not_spaced()
    .msg("'액체'의 오타가 아닌가요?").build(),

    *rule().id("REP_쓸데")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .forms({"때", "떄"})
    .forms({"없", "없이"}).if_not_spaced().context()
    .msg("'쓸데'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_떄_1")
    .NOT(tag_form(Tag.동사, "쓰")).context()
    .NOT(tag_form(Tag.관형사형전성어미, "ᆯ")).context()
    .form("떄")
    .msg("'때'의 오타가 아닌가요?").build(),

    *rule().id("REP_떄_2")
    .NOT(tag_form(Tag.동사, "쓰")).context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").if_spaced().context()
    .form("떄")
    .msg("'때'의 오타가 아닌가요?").build(),

    *rule().id("REP_재배")
    .tag_form(Tag.일반명사, "제배")
    .msg("'재배'의 오타가 아닌가요?").build(),

    *rule().id("REP_주눅")
    .tag_form(Tag.일반명사, "주늑")
    .msg("'주눅'의 오타가 아닌가요?").build(),

    *rule().id("REP_번지르르")
    .tag_form(Tag.일반명사, "말").context()
    .any().context()
    .tag_form(Tag.일반부사, "번드르르")
    .msg("'말에 실속이 없는 모양'의 의미로는 '번지르르'가 올바른 표현입니다.").build(),

    *rule().id("REP_죗값")
    .tag_form(Tag.일반명사, "죄")
    .tag_form(Tag.일반명사, "값").if_not_spaced()
    .msg("'죗값'이 올바른 표현입니다.").build(),

    *rule().id("REP_화병")
    .tag_form(Tag.일반명사, "홧병")
    .msg("'화병'이 올바른 표현입니다.").build(),

    *rule().id("REP_회귀")
    .tag_form(Tag.일반명사, "회기")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).context()
    .msg("'회귀'의 오타가 아닌가요?").build(),

    *rule().id("REP_반대편")
    .tag_form(Tag.일반명사, "반대펴")
    .msg("'반대편'의 오타가 아닌가요?").build(),

    *rule().id("REP_율_ㄴ받침")
    .batchim("ᆫ")
    .tag_form(Tag.명사파생접미사, "률")
    .msg("'{dform[0]}율'의 오타가 아닌가요?")
    .detail("ㄴ받침으로 끝나는 명사에는 '율'을 사용해야 합니다.").build(),
    
    *rule().id("REP_율_받침없음")
    .no_batchim()
    .tag_form(Tag.명사파생접미사, "률")
    .msg("'{dform[0]}율'의 오타가 아닌가요?")
    .detail("받침 없는 명사에는 '율'을 사용해야 합니다.").build(),
    
    *rule().id("REP_률")
    .AND(any_batchim(), NOT(batchim("ᆫ")))
    .tag_form(Tag.명사파생접미사, "율")
    .msg("'{dform[0]}률'의 오타가 아닌가요?")
    .detail("ㄴ받침 이외의 받침 있는 명사에는 '률'을 사용해야 합니다.").build(),

    *rule().id("REP_산 넘어 산")
    .tag_form(Tag.일반명사, "산").context()
    .tag_form(Tag.일반명사, "너머")
    .tag_form(Tag.일반명사, "산").context()
    .tag(Tag.긍정지정사).context()
    .msg("'산 넘어 산'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_요새")
    .tag_form(Tag.일반명사, "요세")
    .msg("'요새'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_어리바리")
    .form("어리버리")
    .msg("'어리바리'가 올바른 표현입니다.").build(),

    *rule().id("REP_염치 불고")
    .tag_form(Tag.일반명사, "염치")
    .form("불구")
    .msg("'염치 불고(不顧)'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_팻말")
    .tag_form(Tag.일반명사, "펫말")
    .msg("'팻말'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_비스름")
    .tag_form(Tag.일반명사, "비스무리")
    .msg("'비스무리'는 비표준어이므로 '비스름'으로 쓸 것을 권장합니다.").build(),
    
    *rule().id("REP_비스름_3")
    .tag_form(Tag.일반명사, "비스무레")
    .msg("'비스무리'의 오타가 아닌가요? '비스무리'는 비표준어이므로 '비스름'으로 쓸 것을 권장합니다.").build(),
    
    *rule().id("REP_꼴찌")
    .tag_form(Tag.일반명사, "꼴지")
    .msg("'꼴찌'가 올바른 표현입니다.").build(),

    *rule().id("REP_뜬금")
    .tag_form(Tag.일반명사, "뜬끔")
    .OR(tag_form(Tag.형용사, "없"), tag_form(Tag.일반부사, "없이")).if_not_spaced().context()
    .msg("'뜬금'이 올바른 표현입니다.").build(),

    *rule().id("REP_덮개")
    .tag_form(Tag.일반명사, "덮게")
    .msg("'덮개'의 오타가 아닌가요?").build(),

    *rule().id("REP_지우개")
    .tag_form(Tag.일반명사, "지우게")
    .msg("'지우개'의 오타가 아닌가요?").build(),

    *rule().id("REP_날아차기")
    .tag_form(Tag.동사, "나르")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "차")
    .tag_form(Tag.명사형전성어미, "기")
    .msg("'날아차기'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_향후")
    .tag_form(Tag.일반명사, "항후")
    .msg("'향후(向後)'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_웬만")
    .AND(tag(Tag.어근), forms({"앵간", "엥간"}))
    .msg("'웬만'이 올바른 표현입니다.").build(),

    *rule().id("REP_명사+끼")
    .tag(Tag.일반명사)
    .tag_form(Tag.명사파생접미사, "끼")
    .msg("'{dform[0]}기'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_색상+끼").rank(2)
    .AND(tags({Tag.형용사, Tag.형용사규칙활용}), forms(색상_ADJ_FORMS))
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "끼")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆫ", "관형사형전성어미")) 기\'가 올바른 표현입니다.').build(),
    
    *rule().id("REP_색상+끼_2").rank(2)
    .forms(색상_NOUNS)
    .tag_form(Tag.일반명사, "끼")
    .msg('\'{form[0]} 기\'가 올바른 표현입니다.').build(),

    *rule().id("REP_체감")
    .tag_form(Tag.일반명사, "채감")
    .msg("'체감'의 오타가 아닌가요?").build(),

    *rule().id("REP_자체")
    .tag_form(Tag.일반명사, "자채")
    .msg("'자체'의 오타가 아닌가요?").build(),

    *rule().id("REP_순위")
    .tag_form(Tag.일반명사, "순의")
    .msg("'순위'의 오타가 아닌가요?").build(),

    *rule().id("REP_해코지")
    .tag_form(Tag.일반명사, "해꼬지")
    .msg("'해코지'가 올바른 표현입니다.").build(),

    *rule().id("REP_사달")
    .tag_form(Tag.일반명사, "사단")
    .any().opt().context()
    .any().opt().context()
    .AND(tag(Tag.동사), forms({"나", "벌어지", "일어나"})).context()
    .msg("'사달이 merge(({form[1]}, \"동사\"), (\"다\", \"종결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("REP_일정_1")
    .form("일")
    .form("점").if_not_spaced()
    .AND(tag(Tag.일반명사), forms({"레벨", "수준"})).context()
    .msg("'일정'의 오타가 아닌가요?").build(),

    *rule().id("REP_일정_2")
    .form("일")
    .form("점").if_not_spaced()
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).if_not_spaced().context()
    .msg("'일정'의 오타가 아닌가요?").build(),

    *rule().id("REP_짝꿍")
    .tag_form(Tag.일반명사, "짝궁")
    .msg("'짝꿍'이 올바른 표현입니다.").build(),

    *rule().id("REP_싫증")
    .tag_form(Tag.일반명사, "실증")
    .tag_form(Tag.주격조사, "이").context()
    .tag_form(Tag.동사, "나").context()
    .msg("'싫증'의 오타가 아닌가요?").build(),

    *rule().id("REP_한몫")
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.관형사, "한")
    .tag_form(Tag.일반명사, "목").if_not_spaced()
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).context()
    .msg("'한몫'의 오타가 아닌가요?").build(),

    *rule().id("REP_한몫_2")
    .tag_form(Tag.보조사, "도").context()
    .tag_form(Tag.일반명사, "한목")
    .AND(tags({Tag.동사파생접미사, Tag.동사}), form("하")).context()
    .msg("'한몫'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_피라미")
    .tag_form(Tag.일반명사, "피래미")
    .msg("'피라미'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_기억")
    .tag_form(Tag.일반명사, "형상").context()
    .tag_form(Tag.일반명사, "기역")
    .tag(Tag.일반명사).context()
    .msg("'기억'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_추정")
    .tag_form(Tag.일반명사, "추청")
    .tag_form(Tag.동사파생접미사, "되").if_not_spaced().context()
    .msg("'추정'의 오타가 아닌가요?").build(),

    *rule().id("REP_재갈")
    .form("제갈")
    .any().opt().context()
    .AND(tag(Tag.동사), forms({"물리", "씌우"})).context()
    .msg("'재갈'의 오타가 아닌가요?").build(),

    *rule().id("REP_출몰")
    .tag_form(Tag.일반명사, "출물")
    .msg("'출몰'의 오타가 아닌가요?").build(),

    *rule().id("REP_색채")
    .tag_form(Tag.일반명사, "색체")
    .msg("'색채'의 오타가 아닌가요?").build(),

    *rule().id("REP_이야기")
    .tag_form(Tag.일반명사, "이아기")
    .msg("'이야기'의 오타가 아닌가요?").build(),

    *rule().id("REP_개박살")
    .tag_form(Tag.일반명사, "개발살")
    .msg("'개박살'의 오타가 아닌가요?").build(),

    *rule().id("REP_산재")
    .tag_form(Tag.일반명사, "산제")
    .msg("'산재'의 오타가 아닌기요?").build(),

    *rule().id("REP_침입")
    .tag_form(Tag.일반명사, "칩입")
    .msg("'침입'의 오타가 아닌가요?").build(),

    *rule().id("REP_쯤")
    .tags({Tag.일반명사, Tag.의존명사}).context()
    .tag_form(Tag.일반명사, "쯔음").if_not_spaced()
    .msg("'쯤'이 올바른 표현입니다.").build(),

    *rule().id("REP_쯤_2")
    .tag_form(Tag.일반명사, "때").context()
    .tag_form(Tag.의존명사, "즈음")
    .msg("'쯤'이 올바른 표현입니다.").build(),

    *rule().id("REP_즈음")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.일반명사, "쯔음").if_spaced()
    .msg("'즈음'이 올바른 표현입니다.").build(),

    *rule().id("REP_꾀")
    .tag_form(Tag.일반부사, "꽤")
    .any().opt().context()
    .tag_form(Tag.동사, "부리").context()
    .msg("'꾀'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_권유")
    .tag_form(Tag.일반명사, "건유")
    .msg("'권유'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_사태")
    .form("사테")
    .msg("'사태'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_마구잡이")
    .tag_form(Tag.일반부사, "마구")
    .tag_form(Tag.일반명사, "자비").if_not_spaced()
    .msg("'마구잡이'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_물건")
    .tag_form(Tag.일반명사, "몰건")
    .msg("'물건'의 오타가 아닌가요?").build(),

    *rule().id("REP_요소")
    .tag_form(Tag.일반명사, "요쇼")
    .msg("'요소'의 오타가 아닌가요?").build(),

    *rule().id("REP_제출")
    .tag_form(Tag.일반명사, "재출")
    .msg("'제출'의 오타가 아닌가요?").build(),

    *rule().id("REP_갖가지").rank(2)
    .tag_form(Tag.관형사, "각")
    .tag_form(Tag.의존명사, "가지").if_not_spaced()
    .msg("'갖가지'의 오타가 아닌가요? '가지마다'의 의미라면 '각 가지'로 띄어 써야 합니다.").build(),

    *rule().id("REP_젬병")
    .tag_form(Tag.일반명사, "잼")
    .tag_form(Tag.일반명사, "병").if_not_spaced()
    .msg("'형편없다'의 의미라면 '젬병'이 올바른 표현입니다. '잼을 담는 병'의 의미라면 '잼 병'으로 띄어 써야 합니다.").build(),

    *rule().id("REP_체재")
    .tag_form(Tag.일반명사, "체제")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced().context()
    .msg("'체재(滯在)'의 오타가 아닌가요?").build(),

    *rule().id("REP_유례")
    .tag_form(Tag.일반명사, "유래")
    .tag_form(Tag.형용사, "없").if_not_spaced().context()
    .tag_form(Tag.관형사형전성어미, "는").context()
    .msg("'전에 보지 못한'의 의미라면 '유례'가 올바른 표현입니다. '유래가 존재하지 않는다'라면 '유래 없다'로 띄어 써야 합니다.").build(),
    
    *rule().id("REP_단련")
    .tag_form(Tag.일반명사, "달련")
    .msg("'단련'의 오타가 아닌가요?").build(),

    *rule().id("REP_과정").rank(2)
    .tag_form(Tag.접속조사, "과").if_spaced()
    .tag_form(Tag.일반명사, "전").if_not_spaced()
    .tag_form(Tag.부사격조사, "에서").context()
    .msg("'과정'의 오타가 아닌가요?").build(),

    *rule().id("REP_최적")
    .tag_form(Tag.체언접두사, "최")
    .tag_form(Tag.일반명사, "척")
    .msg("'최적'의 오타가 아닌가요?").build(),

    *rule().id("REP_체력")
    .tag_form(Tag.일반명사, "채력")
    .msg("'체력'의 오타가 아닌가요?").build(),

    *rule().id("REP_얘기")
    .AND(tag(Tag.관형사형전성어미), forms({"ᆫ다는", "라는", "다는"})).context()
    .tag_form(Tag.일반명사, "애기")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.동사규칙활용, "듣").context()
    .msg("'얘기'의 오타가 아닌가요?").build(),

    *rule().id("REP_얘기_2")
    .AND(tags({Tag.관형사형전성어미, Tag.연결어미}), forms({"ᆫ다는", "라는", "다는"})).context()
    .tag_form(Tag.일반명사, "예기")
    .tags({Tag.긍정지정사, Tag.부사격조사, Tag.목적격조사, Tag.종결부호}).context()
    .msg("'이야기'의 의미라면 '얘기'가 올바른 표현입니다.").build(),

    *rule().id("REP_얘기_3")
    .tag_form(Tag.일반명사, "때").context()
    .tag(Tag.관형격조사).context()
    .tag_form(Tag.일반명사, "예기")
    .tags({Tag.긍정지정사, Tag.부사격조사, Tag.목적격조사, Tag.종결부호}).context()
    .msg("'이야기'의 의미라면 '얘기'가 올바른 표현입니다.").build(),

    *rule().id("REP_얘기_4")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.동사, "대하").context()
    .tag_form(Tag.관형사형전성어미, "ᆫ").context()
    .tag_form(Tag.일반명사, "예기")
    .any().context()
    .tag_form(Tag.동사, "나오").context()
    .msg("'이야기'의 의미라면 '얘기'가 올바른 표현입니다.").build(),

    *rule().id("REP_폐쇄")
    .tag_form(Tag.일반명사, "폐쇠")
    .msg("'폐쇄'가 올바른 표현입니다.").build(),

    *rule().id("REP_주야장천")
    .tag_form(Tag.일반명사, "주구장창")
    .msg("'주야장천'이 올바른 표현입니다.").build(),

    *rule().id("REP_경험")
    .tag_form(Tag.일반명사, "겅험")
    .msg("'경험'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_만끽")
    .tag_form(Tag.일반명사, "만찍")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced().context()
    .msg("'만끽'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_기재")
    .tag_form(Tag.부사격조사, "에").context()
    .tag_form(Tag.일반명사, "기제")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되")).context()
    .msg("'기재'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_해제")
    .tag_form(Tag.일반명사, "해재")
    .msg("'해제'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_해제_2")
    .tag_form(Tag.일반명사, "헤제")
    .msg("'해제'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_제외")
    .tag_form(Tag.일반명사, "재외")
    .AND(tags({Tag.보조용언, Tag.동사파생접미사, Tag.동사, Tag.형용사파생접미사}), form("하")).context()
    .msg("'제외'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_제외_2")
    .tag_form(Tag.일반명사, "재외")
    .tag_form(Tag.부사격조사, "하고").context()
    .msg("'제외'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_동행")
    .tag_form(Tag.일반명사, "동핸")
    .msg("'동행'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_슬하")
    .tag_form(Tag.일반명사, "술")
    .tag_form(Tag.명사파생접미사, "하").if_not_spaced()
    .tag_form(Tag.부사격조사, "에").context()
    .tag(Tag.일반명사).context()
    .msg("'슬하'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_비교")
    .tag_form(Tag.일반명사, "바교")
    .msg("'비교'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_소지")
    .tag_form(Tag.동사파생접미사, "되").context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.일반명사, "소자")
    .tag(Tag.주격조사).context()
    .tag_form(Tag.형용사, "있").context()
    .msg("'소지'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_교체")
    .tag_form(Tag.일반명사, "교채")
    .msg("'교체'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_견제")
    .tag_form(Tag.일반명사, "견재")
    .msg("'견제'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_부각")
    .tag_form(Tag.일반명사, "부곽")
    .forms({"되", "시키"}).context()
    .msg("'부각'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_오해")
    .tag_form(Tag.일반명사, "오헤")
    .msg("'오해'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_폐해")
    .tag_form(Tag.일반명사, "폐혜")
    .msg("'폐해' 또는 '폐허'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_출처")
    .tag_form(Tag.일반명사, "출저")
    .msg("'출처'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_낌새")
    .tag_form(Tag.일반명사, "낌세")
    .msg("'낌새'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_어지럼증")
    .tag_form(Tag.형용사규칙활용, "어지럽")
    .tag_form(Tag.명사형전성어미, "음")
    .tag_form(Tag.일반명사, "증")
    .msg("'어지럼증'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_원활")
    .tag_form(Tag.일반명사, "원할")
    .msg("'원활'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_과부하")
    .tag_form(Tag.일반명사, "과부화")
    .msg("'과부하'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_검댕")
    .tag_form(Tag.일반명사, "검뎅")
    .msg("'검댕'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_새")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.일반명사, "세").if_spaced()
    .tag_form(Tag.일반부사, "없이").context()
    .msg("'사이'의 의미라면 '새'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_소홀")
    .tag_form(Tag.일반명사, "소흘")
    .msg("'소홀'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_폭발")
    .tag_form(Tag.일반명사, "폭팔")
    .msg("'폭발'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_허세")
    .tag_form(Tag.일반명사, "허새")
    .msg("'허세'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_전제")
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반명사, "전재")
    .tag_form(Tag.부사격조사, "로").context()
    .msg("'전제'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_근처")
    .tag_form(Tag.일반명사, "근쳐")
    .msg("'근처'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_대체")
    .tag_form(Tag.일반명사, "대채")
    .msg("'대체'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_입증")
    .tag_form(Tag.일반명사, "입중")
    .msg("'입증'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_항생제") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "항생재")
    .msg("'항생제'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_혐오") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "혐호")
    .msg("'혐오'의 오타가 아닌가요?").build(),

    *rule().id("REP_제시간")
    .tag_form(Tag.체언접두사, "재")
    .form("시간").if_not_spaced()
    .msg("'제시간'의 오타가 아닌가요?").build(),

    *rule().id("REP_남녀")
    .tag(Tag.관형사).context()
    .tag_form(Tag.일반명사, "남")
    .tag_form(Tag.일반명사, "여").if_not_spaced()
    .msg("'남녀'의 오타가 아닌가요?").build(),

    *rule().id("REP_마찬가지")
    .tag_form(Tag.일반명사, "마친가지")
    .msg("'마찬가지'의 오타가 아닌가요?").build(),

    *rule().id("REP_갈래")
    .tag(Tag.숫자).context()
    .tag_form(Tag.일반명사, "갈레")
    .msg("'갈래'의 오타가 아닌가요?").build(),

    *rule().id("REP_경신")
    .forms({"기록"}).context()
    .tag(Tag.목적격조사).context()
    .tag_form(Tag.일반명사, "갱신")
    .msg("'기록을 깨뜨리다'의 의미로는 '경신'이 올바른 표현입니다.").build(),

    *rule().id("REP_땟국")
    .tag_form(Tag.일반명사, "땟")
    .tag_form(Tag.일반명사, "구정물")
    .msg("'땟국' 또는 '때 구정물'이 올바른 표현입니다.").build(),

    *rule().id("REP_땟국_2")
    .tag_form(Tag.일반명사, "땟구정물")
    .msg("'땟국' 또는 '때 구정물'이 올바른 표현입니다.").build(),

    *rule().id("REP_생각")
    .tag_form(Tag.일반명사, "생가")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced().context()
    .msg("'생각'의 오타가 아닌가요?").build(),

    *rule().id("REP_찰나")
    .tag_form(Tag.일반명사, "찰라")
    .msg("'찰나'의 오타가 아닌가요?").build(),

    *rule().id("REP_찰나_2")
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.동사, "차")
    .tag_form(Tag.연결어미, "ᆯ라")  
    .msg("'찰나'의 오타가 아닌가요?").build(),

    *rule().id("REP_횡행")
    .tag_form(Tag.일반명사, "횡")
    .tag_form(Tag.일반명사, "횡").if_not_spaced()
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'횡행(橫行)'이 올바른 표현입니다.").build(),

    *rule().id("REP_공짜")
    .tag_form(Tag.일반명사, "꽁짜")
    .msg("'공짜'가 올바른 표현입니다.").build(),
    
    *rule().id("REP_적립")
    .tag_form(Tag.일반명사, "적랍")
    .msg("'적립'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_역량") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "역랑")
    .msg("'역량'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_위험")
    .tag_form(Tag.일반명사, "위혐")
    .msg("'위험' 또는 '위협'의 오타가 아닌가요?").build(),

    *rule().id("REP_특성")
    .tag_form(Tag.일반명사, "특정")
    .tag_form(Tag.명사파생접미사, "상").if_not_spaced()
    .msg("'특성상'의 오타가 아닌가요?").build(),

    *rule().id("REP_싸움") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "싸음")
    .msg("'싸움'의 오타가 아닌가요?").build(),

    *rule().id("REP_벼랑")
    .tag_form(Tag.일반명사, "벼")
    .tag_form(Tag.일반명사, "량").if_not_spaced()
    .msg("'벼랑'의 오타가 아닌가요? '벼의 양'이라면 '벼 양'이 올바른 표현입니다.").build(),

    *rule().id("REP_벼랑_2") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "벼량")
    .msg("'벼랑'의 오타가 아닌가요? '벼의 양'이라면 '벼 양'이 올바른 표현입니다.").build(),

    *rule().id("REP_평야지대") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "평아지대")
    .msg("'평야 지대'의 오타가 아닌가요?").build(),

    *rule().id("REP_전향") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "전항")
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'전향(轉向)'의 오타가 아닌가요?").build(),

    *rule().id("REP_간헐적") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "간혈")
    .tag_form(Tag.명사파생접미사, "적")
    .msg("'간헐적'이 올바른 표현입니다.").build(),

    *rule().id("REP_심각") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "심긱")
    .msg("'심각'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_번역") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "변역")
    .tag(Tag.동사파생접미사).context()
    .msg("'번역'의 오타가 아닌가요?").build(),

    *rule().id("REP_뺨")
    .tag_form(Tag.일반명사, "빰")
    .tag_form(Tag.동사, "치")
    .msg("'뺨치다'의 오타가 아닌가요?").build(),

    *rule().id("REP_유래")
    .forms({"유례", "유레"})
    .tag_form(Tag.동사파생접미사, "되").context()
    .msg("'유래'의 오타가 아닌가요?").build(),

    *rule().id("REP_잠입")
    .tag_form(Tag.일반명사, "잡입")
    .msg("'잠입'의 오타가 아닌가요?").build(),

    *rule().id("REP_제시")
    .AND(tag(Tag.일반명사), forms({"의견"})).context()
    .tags(TagGroup.조사).context()
    .tag_form(Tag.일반명사, "재시")
    .msg("{form[0]}batchim(\"을\", \"를\") '제시하다'가 올바른 표현입니다.").build(),

    *rule().id("REP_페허") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "페허")
    .msg("'폐허'의 오타가 아닌가요?").build(),

    *rule().id("REP_게재")
    .forms({"SNS", "인터넷", "신문", "언론", "기사"}).context()
    .tags({Tag.부사격조사, Tag.주격조사}).opt().context()
    .tag(Tag.일반명사).context().opt()
    .tag(Tag.주격조사).context().opt()
    .tag_form(Tag.일반명사, "개재")
    .msg("'게재'가 올바른 표현입니다.").build(),

    *rule().id("REP_빗금") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "빚금")
    .msg("'빗금'이 올바른 표현입니다.").build(),

    *rule().id("REP_만반")
    .tag_form(Tag.수사, "만")
    .tag_form(Tag.보조사, "만")
    .tag_form(Tag.관형격조사, "의").context()
    .tag_form(Tag.일반명사, "준비").context()
    .msg("'만반의 준비'가 올바른 표현입니다.").build(),

    *rule().id("REP_여럿") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "여렷")
    .msg("'여럿'의 오타가 아닌가요?").build(),

    *rule().id("REP_흰색").rank(2)
    .tag_form(Tag.동사, "휘")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .tag_form(Tag.일반명사, "색").if_not_spaced()
    .msg("'흰색'의 오타가 아닌가요?").build(),

    *rule().id("REP_풍경") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "풍겸")
    .msg("'풍경'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_비효율")
    .tag_form(Tag.일반명사, "비효").context()
    .tag_form(Tag.동사, "울").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "적").if_not_spaced().context()
    .msg("'비효율'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_채취").rank(2)
    .tag_form(Tag.일반명사, "체")
    .tag_form(Tag.동사, "취하").if_not_spaced()
    .msg("'채취'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_채취_2").rank(2)
    .tag_form(Tag.일반명사, "체취")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced().context()
    .msg("'채취'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_항간").rank(2)
    .NOT(tag(Tag.일반명사)).context()
    .tag_form(Tag.일반명사, "향")
    .tag_form(Tag.의존명사, "간").if_not_spaced()
    .msg("'사람들 사이'의 의미인 경우, '항간(巷間)'이 올바른 표현입니다.").build(),
    
    *rule().id("REP_제초제") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "제초재")
    .msg("'제초제'의 오타가 아닌가요?").build(),

    *rule().id("REP_제작진") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "재작진")
    .msg("'제작진'의 오타가 아닌가요?").build(),

    *rule().id("REP_삭재")
    .tag_form(Tag.일반명사, "삭재")
    .msg("'삭제'의 오타가 아닌가요?").build(),

    *rule().id("REP_논제") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "논재")
    .msg("'논제'의 오타가 아닌가요?").build(),

    *rule().id("REP_왜곡")
    .tag_form(Tag.일반명사, "외곡")
    .msg("'왜곡'의 오타가 아닌가요?").build(),

    *rule().id("REP_덫")
    .tag_form(Tag.일반명사, "덪")
    .msg("'덫'의 오타가 아닌가요?").build(),

    *rule().id("REP_벌렉") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "벌렉")
    .msg("'벌레'의 오타가 아닌가요?").build(),
    
    *rule().id("REP_햇빛")
    .tag_form(Tag.체언접두사, "햇")
    .tag_form(Tag.일반명사, "빚").if_not_spaced()
    .msg("'햇빛'의 오타가 아닌가요?").build(),

    *rule().id("REP_바깥")
    .tag_form(Tag.일반명사, "바깧")
    .msg("'바깥'의 오타가 아닌가요?").build(),

    *rule().id("REP_장면") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "장몀")
    .msg("'장면'의 오타가 아닌가요?").build(),

    *rule().id("REP_위원장").rank(2)
    .tag_form(Tag.일반명사, "심사").context()
    .tag_form(Tag.관형격조사, "의").if_not_spaced()
    .tag_form(Tag.일반명사, "원장").if_not_spaced()
    .msg("'위원장'의 오타가 아닌가요?").build(),

    *rule().id("REP_흠집")
    .tag_form(Tag.일반명사, "흔")
    .tag_form(Tag.일반명사, "집").if_not_spaced()
    .msg("'흠집'의 오타가 아닌가요?").build(),

    *rule().id("REP_세력")
    .tag_form(Tag.관형사, "새")
    .tag_form(Tag.명사파생접미사, "력").if_not_spaced()
    .msg("'세력'의 오타가 아닌가요?").build(),

    *rule().id("REP_제지")
    .tag_form(Tag.일반명사, "재지")
    .tag_form(Tag.동사파생접미사, "당하").context()
    .msg("'제지'의 오타가 아닌가요?").build(),

    *rule().id("REP_정면")
    .tag_form(Tag.일반명사, "정명")
    .tag_form(Tag.부사격조사, "으로").context()
    .tag_form(Tag.일반명사, "공격").context()
    .msg("'정면'의 오타가 아닌가요?").build(),

    *rule().id("REP_전락")
    .tag_form(Tag.일반명사, "전략")
    .tag_form(Tag.동사파생접미사, "하")
    .msg("'나쁜 상태가 되다'의 의미인 경우에는 '전락(轉落)'이 올바른 표현입니다.").build(),

    *rule().id("REP_한순간").rank(2)
    .tag_form(Tag.일반명사, "단순")
    .tag_form(Tag.의존명사, "간").if_not_spaced()
    .msg("'한순간' 또는 '단숨'이 올바른 표현입니다.").build(),
]

_MIF = [
    *abbr_vowel_ending_connectives("서툴", Tag.형용사, "서투르", Tag.형용사),
    *abbr_vowel_ending_connectives("머물", Tag.동사, "머무르", Tag.동사),
    *abbr_vowel_ending_connectives("서둘", Tag.형용사, "서두르", Tag.형용사),
    *abbr_vowel_ending_connectives("내딛", Tag.동사불규칙활용, "내디디", Tag.동사),
    *abbr_vowel_ending_connectives("쏴붙이", Tag.동사, "쏘아붙이", Tag.동사),

    *nng_컨대("추정"),

    *rule().id("MIF_어간에 어 없이 바로 결합한 경우")
    .AND(tag(Tag.동사), forms({"쬐"}))
    .AND(tag(Tag.연결어미), forms({"도"}))
    .msg('\'merge(({form[0]}, "동사"), ("어", "연결어미"), ({dform[1]}, "연결어미"))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("MIF_ㄹ용언_1")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}), batchim("ᆯ"))
    .tag_form(Tag.선어말어미, "으시")
    .NOT(AND(tag(Tag.선어말어미), forms({"엇"})))
    .msg("'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}), ({dform[2]}, {dtag[2]}))'batchim(\"으로\", \"로\") 써야 합니다.").build(),

    *rule().id("MIF_ㄹ용언_2_었")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}), batchim("ᆯ"))
    .tag_form(Tag.선어말어미, "으시")
    .tag_form(Tag.선어말어미, "었")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으시\", \"선어말어미\"), (\"었\", \"선어말어미\"))'batchim(\"으로\", \"로\") 써야 합니다.").build(),

    *rule().id("MIF_ㄹ용언_2_엇")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}), batchim("ᆯ"))
    .tag_form(Tag.선어말어미, "으시")
    .tag_form(Tag.선어말어미, "엇")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으시\", \"선어말어미\"), (\"었\", \"선어말어미\"))'batchim(\"으로\", \"로\") 써야 합니다.").build(),

    *rule().id("MIF_ㄹ용언_3")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}), batchim("ᆯ"))
    .tag_form(Tag.관형사형전성어미, "은")
    .NOT(form("체")).context() # 알은체
    .msg("'merge(({dform[0]}, \"동사\"), (\"ᆫ\", \"관형사형전성어미\"))'batchim(\"으로\", \"로\") 써야 합니다.").build(),

    *rule().id("MIF_ㄹ용언_4")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.형용사, Tag.형용사규칙활용, Tag.형용사불규칙활용}), batchim("ᆯ"))
    .AND(tag(Tag.연결어미), forms({"으면", "으니까", "은지"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), ({dform[1]}, {dtag[1]}))'batchim(\"으로\", \"로\") 써야 합니다.").build(),

    *rule().id("MIF_ㄹ용언_풀다")
    .tag(Tag.주격조사).context()
    .tag_form(Tag.일반명사, "풀")
    .tag_form(Tag.보조사, "은")
    .tag(Tag.일반명사).context()
    .msg("'풀다'를 의도한 것이라면 '푼'이 올바른 표현입니다.").build(),

    *rule().id("MIF_~어서_뒤져서")
    .tag_form(Tag.일반명사, "뒤저서").if_spaced()
    .msg("'뒤져서'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어서_뒤져서_2")
    .tag_form(Tag.일반명사, "뒤").if_spaced()
    .tag_form(Tag.일반명사, "저서").if_not_spaced()
    .msg("'뒤져서'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어서_내려져서")
    .tag_form(Tag.동사, "내리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반명사, "저서").if_not_spaced()
    .msg("'내려져서'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_~어져").rank(2)
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("어")).context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_2")
    .tag_form(Tag.일반명사, "빠").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .tag_form(Tag.보조용언, "있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_3")
    .tag_form(Tag.일반부사, "이어").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .tag_form(Tag.형용사, "있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_처져 있다")
    .tag_form(Tag.일반명사, "처").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .tag_form(Tag.형용사, "있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_처져 있다_2").rank(2)
    .tag_form(Tag.일반부사, "축").context()
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.관형사, "저")
    .form("있").context()
    .msg("'처져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_쓰러져")
    .tag_form(Tag.동사, "쓰").context()
    .tag_form(Tag.연결어미, "러").if_not_spaced().context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .form("있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_부러져")
    .tag_form(Tag.일반부사, "부러").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_주어져")
    .tag(Tag.주격조사).context()
    .tag_form(Tag.일반명사, "주어저")
    .msg("'주어져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_처져")
    .tag_form(Tag.일반명사, "처저")
    .form("있").context()
    .msg("'처져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_동사+연결어미어+관형사저")
    .AND(tag(Tag.동사), forms({"가리", "합치", "버리", "옮기", "밝히", "꾸리", "가리", "졸리", "그리"})).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'져'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_~어져_정해져") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "정해저")
    .tag_form(Tag.형용사, "있").context()
    .msg("'정해져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_걸쳐져") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "걸처저")
    .form("있").context()
    .msg("'걸쳐져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_널브러져") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "널브러저")
    .form("있").context()
    .msg("'널브러져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_빠져")
    .tag_form(Tag.일반명사, "빠").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .form("있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_각져")
    .tag_form(Tag.일반명사, "각")
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .form("있").context()
    .msg("'각져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_삐져")
    .tag_form(Tag.일반명사, "삐")
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'삐져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_나뉘어져")
    .tag_form(Tag.동사, "나뉘")
    .tag_form(Tag.연결어미, "여")
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'나뉘어져'의 오타가 아닌가요? 단, '나뉘어지다'는 이중 피동 표현이므로 '나뉘어'로 쓸 것을 권장합니다.").build(),

    *rule().id("MIF_~어져_알려져")
    .tag_form(Tag.동사, "알리").context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.관형사, "저")
    .form("있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_동사+연결어미어+명사져서")
    .AND(tag(Tag.동사), forms({"떨", "알리", "그리"}))
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반명사, "저서").if_not_spaced()
    .msg("'merge(({form[0]}, \"동사\"), (\"어\", \"연결어미\"))져서'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_번져 있다")
    .tags(TagGroup.조사 | {Tag.연결어미}).context()
    .tag_form(Tag.의존명사, "번").context()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .form("있").context()
    .msg("'져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_어우러져")
    .tag_form(Tag.감탄사, "어")
    .tag_form(Tag.일반명사, "우려").if_not_spaced()
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'어우러져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_어우러져_2")
    .tag_form(Tag.동사, "어울리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .msg("'어우러져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_어우러져_3") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "어우려저")
    .msg("'어우러져'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_느려져서")
    .tag_form(Tag.형용사, "느리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반명사, "저서").if_not_spaced()
    .msg("'느려져서'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~어져_합쳐져서")
    .tag_form(Tag.일반명사, "합")
    .tag_form(Tag.동사, "처지").if_not_spaced()
    .tag_form(Tag.연결어미, "어서")
    .msg("'합쳐져서'의 오타가 아닌가요?").build(),

    *rule().id("MIF_이었다")
    .AND(tags({Tag.주격조사, Tag.수사}), form("이"))
    .tag_form(Tag.긍정지정사, "이")
    .tag_form(Tag.선어말어미, "었")
    .msg("'이었다'로 써야 합니다.").build(),

    *rule().id("MIF_~려야")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.동사파생접미사})
    .tag_form(Tag.연결어미, "ᆯ래")
    .tag_form(Tag.보조사, "야")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려야\", \"연결어미\"))'가 올바른 표현입니다.").build(),

    # 뭘 표현하려고 했는지 모르겠음. 오탐이 너무 많아서 주석 처리
    # *rule()
    # .tag_form(Tag.형용사규칙활용, "낫")
    # .tag_form(Tag.연결어미, "어")
    # .tag_form(Tag.보조용언, "지")
    # .msg("'나아지다'의 오타가 아닌가요?")
    # .build(),

    *rule().id("MIF_본뜨다")
    .tag_form(Tag.동사, "본따")
    .tags({Tag.연결어미, Tag.관형사형전성어미, Tag.선어말어미, Tag.명사형전성어미, Tag.명사파생접미사})
    .msg('\'본merge(("뜨", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.') # fixme - merge 메서드 오동작 중. 토크나이저 쪽 문제로 보임
    .build(),

    *rule().id("MIF_덮이다")
    .tag_form(Tag.동사, "덮히")
    .msg("'덮이다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_돋치다")
    .tag_form(Tag.동사, "돋히")
    .any()
    .msg("'merge((\"돋치\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("MIF_안팎")
    .form("안")
    .tag_form(Tag.일반명사, "밖").if_not_spaced()
    .msg("'안팎'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_꾐")
    .tag_form(Tag.일반명사, "꾀임")
    .msg("'꼬임' 또는 '꾐'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_연도")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.의존명사, "년도").if_spaced()
    .msg("'연도'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_걸맞다")
    .tag_form(Tag.형용사, "걸맞")
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'걸맞은'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_~ㅂ시요")
    .tag_form(Tag.종결어미, "ᆸ시요")
    .msg("'~ᆸ시오'가 올바른 표현입니다.").build(),

    *rule().id("MIF_빌리다")
    .tag_form(Tag.일반명사, "자리").context()
    .tag_form(Tag.목적격조사, "를").context()
    .tag_form(Tag.동사, "빌")
    .msg("'자리를 빌려'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_놀라게 하다")
    .tag_form(Tag.동사, "놀래키")
    .msg("'놀래키다'는 비표준어이므로 '놀라게 하다' 등으로 써야 합니다.").build(),
    
    *rule().id("MIF_첩어_대다")
    .AND(tag(Tag.일반부사), forms({"두근두근", "중얼중얼", "바들바들"}))
    .form("거리")
    .msg("첩어에는 '-거리다'가 결합할 수 없습니다. '{form[0]}대다' 등으로 수정해 주세요.").build(),
    
    *rule().id("MIF_잠그다")
    .tag_form(Tag.동사, "잠구")
    .any()
    .msg("'merge((\"잠그\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("MIF_치르다")
    .tag_form(Tag.동사, "치루")
    .any()
    .msg("'merge((\"치르\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("MIF_담그다")
    .tag_form(Tag.동사, "담구")
    .any()
    .msg("'merge((\"담그\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("MIF_돋우다")
    .tag_form(Tag.동사, "돋구")
    .msg("'안경의 도수를 높이다'가 아닌 경우에는 '돋우다'로 써야 합니다. (예시: 입맛을 돋우는 향기)").build(),
    
    *rule().id("MIF_고다")
    .tag_form(Tag.동사, "고")
    .form("으면")
    .msg("'고다'의 활용형은 '고면'입니다.").build(),
    
    *rule().id("MIF_모자라다")
    .tag_form(Tag.동사, "모자르")
    .any()
    .msg("'merge((\"모자라\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("MIF_널브러지다")
    .tag_form(Tag.동사, "널부러지")
    .msg("'널브러지다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_움츠리다")
    .tag_form(Tag.동사, "움추리")
    .msg("'움츠리다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_짚이다")
    .tag_form(Tag.동사, "짚히")
    .msg("'짚이다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_얽히고설키다")
    .AND(tag(Tag.동사), forms({"얽히고섥히", "얼키고설키", "얽키고섥히", "얽히고섥이"}))
    .msg("'얽히고설키다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_줍다")
    .tag_form(Tag.동사불규칙활용, "줏")
    .any()
    .msg("'merge((\"줍\", \"동사규칙활용\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("MIF_줍다_2")
    .tag_form(Tag.동사, "주")
    .AND(tag(Tag.연결어미), forms(모음연결어미_FORMS - {"어", "어서", "어야", "어도"}))
    .msg("'줍다'의 의미라면 'merge((\"줍\", \"동사규칙활용\"), ({form[1]}, \"연결어미\"))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
        
    *rule().id("MIF_쓰여 있다")
    .tag_form(Tag.동사, "쓰")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "있")
    .msg("'쓰여 있다'가 올바른 표현입니다.").build(),

    # *rule()
    # .tag_form(Tag.동사, "날으")
    # .msg("'날다'는 '나셨다', '날면'으로 써야 합니다.")
    # .build(),
    
    *rule().id("MIF_날다")
    .tag_form(Tag.동사, "날으")
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'나는'이 올바른 표현입니다.").build(),

    *rule().id("MIF_날다_2")
    .tag_form(Tag.동사, "날으")
    .tag_form(Tag.연결어미, "면")
    .msg("'날면'이 올바른 표현입니다.").build(),

    *rule().id("MIF_형용사_~지 않은")
    .tags({Tag.형용사, Tag.형용사불규칙활용, Tag.형용사규칙활용}).context()
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않")
    .form("는")
    .msg("'않은'이 올바른 표현입니다.")
    .detail("형용사는 '~지 않은'의 형태로 써야 합니다.\n예시: 예쁘지 않은 꽃").build(),
    
    *rule().id("MIF_형용사_~지 않은_2")
    .tag(Tag.어근).context()
    .tag_form(Tag.형용사파생접미사, "하").context()
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않")
    .form("는")
    .msg("'않은'이 올바른 표현입니다.")
    .detail("형용사는 '~지 않은'의 형태로 써야 합니다.\n예시: 흔치 않은 꽃").build(),

    *rule().id("MIF_형용사_은")
    .AND(tag(Tag.형용사), forms({"알맞"})) # form 지정하지 않을 시 엄청난 양의 오탐 발생('없은' 등)
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"은\", \"관형사형전성어미\"))'이 올바른 표현입니다.")
    .detail("형용사는 '~은'의 형태로 써야 합니다.\n예시: 알맞은 정답").build(),
    
    *rule().id("MIF_~다시피").rank(2)
    .any()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("다"))
    .tag_form(Tag.보조용언, "싶")
    .tag_form(Tag.연결어미, "이")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"다\", \"연결어미\"))시피'가 올바른 표현입니다.").build(),

    *rule().id("MIF_었어")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.호격조사, "아")
    .msg("'어'의 오타가 아닌가요?").build(),

    *rule().id("MIF_붓다_부운")
    .tag_form(Tag.동사규칙활용, "붓")
    .tag_form(Tag.관형사형전성어미, "운")
    .msg("'부은'이 올바른 표현입니다.").build(),

    *rule().id("MIF_붓다_부으")
    .tag_form(Tag.동사규칙활용, "붓")
    .tag_form(Tag.연결어미, "우")
    .any().context()
    .msg("'부으'가 올바른 표현입니다.").build(),

    *rule().id("MIF_동사_는구나")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}), forms({"모르", "모자라", "좋아하", "닫"}))
    .tag_form(Tag.종결어미, "구나")
    .msg('동사에는 \'는구나\'가 결합하므로, \'merge(({dform[0]}, {dtag[0]}), ("는구나", "종결어미"))\'로 써야 합니다.').build(),

    *rule().id("MIF_일반명사+동사파생접미사_는구나")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.종결어미, "구나")
    .msg('동사에는 \'는구나\'가 결합하므로, \'merge(("하", "동사"), ("는구나", "종결어미"))\'로 써야 합니다.').build(),

    *rule().id("MIF_하는구나")
    .tags({Tag.보조사}).context()
    .AND(tags({Tag.동사}), form("하"))
    .tag_form(Tag.종결어미, "구나")
    .msg('동사에는 \'는구나\'가 결합하므로, \'merge(({dform[0]}, {dtag[0]}), ("는구나", "종결어미"))\'로 써야 합니다.').build(),

    *rule().id("MIF_하는구나_2")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용, Tag.보조용언, Tag.동사파생접미사}).context()
    .tag(Tag.명사형전성어미).context()
    .tag(Tag.보조사).context()
    .AND(tags({Tag.동사, Tag.보조용언}), form("하"))
    .tag_form(Tag.종결어미, "구나")
    .msg('동사에는 \'는구나\'가 결합하므로, \'merge(({dform[0]}, {dtag[0]}), ("는구나", "종결어미"))\'로 써야 합니다.').build(),
    
    *rule().id("MIF_동사_는군")
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}), forms({"모르", "모자라", "좋아하", "닫", "하"}))
    .tag_form(Tag.종결어미, "군")
    .msg('동사에는 \'는군\'이 결합하므로, \'merge(({dform[0]}, {dtag[0]}), ("는군", "종결어미"))\'으로 써야 합니다.').build(),

    *rule().id("MIF_형용사_관형사형전성어미_는")
    .AND(tag(Tag.형용사), forms({"쓰라리", "얼토당토않"}))
    .tag_form(Tag.관형사형전성어미, "는")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆫ", "관형사형전성어미"))\'이 올바른 표현입니다.').build(),

    *rule().id("MIF_돕다")
    .tag_form(Tag.동사, "도우")
    .any()
    .msg('\'돕다\'의 활용형은 \'merge(("돕", "동사규칙활용"), ({dform[1]}, {dtag[1]}))\'batchim("으로", "로") 사용해야 합니다.').build(),
    
    *rule().id("MIF_말이야")
    .AND(tags({Tag.보조용언, Tag.동사, Tag.일반명사}), form("말"))
    .AND(tags({Tag.연결어미, Tag.종결어미, Tag.일반명사}), form("야")).if_not_spaced()
    .msg("'말이야'를 '말야'로 줄여 쓸 수 없습니다.").build(),

    *rule().id("MIF_려")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "ᆯ려")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("려", "연결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("MIF_려_2")
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.동사파생접미사, Tag.보조용언})
    .tag_form(Tag.연결어미, "러")
    .tag_form(Tag.보조용언, "하").context()
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려\", \"연결어미\"))'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_려고")
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.동사파생접미사, Tag.보조용언}) # fixme - ~려다가 같은 경우의 오분해, 집어 삼킬려다가 도로 토해냈다.
    .AND(tag(Tag.연결어미), forms({"ᆯ려고", "ᆯ라고", "을려고"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려고\", \"연결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("MIF_려고_2")
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.동사파생접미사, Tag.보조용언})
    .tag_form(Tag.연결어미, "어")
    .AND(tag(Tag.연결어미), forms({"ᆯ려고", "ᆯ라고"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려고\", \"연결어미\"))'의 오타가 아닌가요?").build(),

    *rule().id("MIF_려는")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .AND(tag(Tag.연결어미), forms({"려는"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려는\", \"관형사형전성어미\"))'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_려는_2")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ려는")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려는\", \"관형사형전성어미\"))'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_으려")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "을라")
    .AND(tags({Tag.보조용언, Tag.동사, Tag.형용사규칙활용}), forms({"치", "하", "그렇", "그러"})).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("으려", "연결어미"))\'가 올바른 표현입니다.').build(),
    
    *rule().id("MIF_으려_2")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.연결어미, "려")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("으려", "연결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("MIF_ㄹ려")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "ᆯ라")
    .AND(tags({Tag.보조용언, Tag.동사, Tag.형용사규칙활용}), forms({"치", "하", "그렇"})).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("려", "연결어미"))\'가 올바른 표현입니다.').build(),

    *rule().id("MIF_으려는")
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.동사파생접미사, Tag.보조용언})
    .tag_form(Tag.관형사형전성어미, "을")
    .AND(tag(Tag.연결어미), forms({"려는"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으려는\", \"관형사형전성어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_으려고").rank(2)
    .tags({Tag.동사, Tag.동사불규칙활용, Tag.동사규칙활용, Tag.동사파생접미사, Tag.보조용언})
    .AND(tag(Tag.연결어미), forms({"을려고", "을라고"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으려고\", \"연결어미\"))'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_으려고_2").rank(2)
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.연결어미, "라고")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("으려고", "연결어미"))\' 또는 \'merge(({dform[0]}, {dtag[0]}), ("으라고", "연결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("MIF_으려고_3").rank(2)
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "으러")
    .tag_form(Tag.인용격조사, "고")
    .tag_form(Tag.동사, "하").context()
    .msg("'으려고'의 오타가 아닌가요?").build(),

    *rule().id("MIF_으려면")
    .tags(TagGroup.용언)
    .AND(tag(Tag.연결어미), form("을려면"))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으려면\", \"연결어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_려면")
    .tags(TagGroup.용언)
    .AND(tag(Tag.연결어미), forms({"ᆯ려면", "ᆯ라면"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려면\", \"연결어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_려면_2")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .AND(tag(Tag.연결어미), forms({"려면", "라면"}))
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려면\", \"연결어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_려나")
    .tags(TagGroup.용언)
    .tag_form(Tag.종결어미, "ᆯ려나")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려나\", \"종결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("MIF_려나_2")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.연결어미, "려나")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려나\", \"종결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("MIF_려나_3")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.종결어미, "려나")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으려나\", \"종결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("MIF_려나_4")
    .any()
    .tag(Tag.긍정지정사)
    .tag_form(Tag.종결어미, "ᆯ려나")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"이\", \"긍정지정사\"), (\"려나\", \"종결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("MIF_려던")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.관형사형전성어미, "려던")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려던\", \"연결어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_려던_2")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "을")
    .tag_form(Tag.관형사형전성어미, "려던")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으려던\", \"연결어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_려던_3")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ려던")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려던\", \"관형사형전성어미\"))'이 올바른 표현입니다.").build(),

    *rule().id("MIF_려다")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.연결어미, "려다")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"려다\", \"연결어미\"))'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_만들다_려고/려면")
    .tag_form(Tag.동사, "만드")
    .AND(tag(Tag.연결어미), forms({"려고", "려면"}))
    .msg("'만들{form[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("MIF_ㄹ받침 용언_라고")
    .batchim("ᆯ")
    .tag(Tag.관형사형전성어미).opt()
    .tag_form(Tag.연결어미, "으라고")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"라고\", \"연결어미\"))'가 올바른 표현입니다.").build(),

    *rule().id("MIF_명사형전성어미_ㅁ_음")
    .AND(tags({Tag.동사, Tag.형용사}), batchim("ᆯ"))
    .tag_form(Tag.관형사형전성어미, "ᆯ").opt()
    .tag_form(Tag.명사형전성어미, "음")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"다\", \"종결어미\"))'의 명사형은 'merge(({dform[0]}, {dtag[0]}), (\"ᆷ\", \"명사형전성어미\"))'이 올바른 표기입니다.").build(),

    *rule().id("MIF_명사형전성어미_ㄻ_만듦")
    .tag_form(Tag.동사, "만드")
    .form("ᆷ")
    .msg("'만듦'이 올바른 표현입니다.").build(),

    *rule().id("MIF_명사형전성어미_ㄻ_빠짐")
    .tag_form(Tag.일반명사, "빠짊")
    .msg("'빠짐'이 올바른 표현입니다.").build(),

    *rule().id("MIF_명사형전성어미_음_드묾")
    .tag_form(Tag.형용사, "드물")
    .tag_form(Tag.종결어미, "음").if_not_spaced()
    .msg("'드묾'의 오타가 아닌가요?").build(),

    *rule().id("MIF_명사형전성어미_음_틂")
    .tag_form(Tag.일반명사, "틀")
    .tag_form(Tag.종결어미, "음").if_not_spaced()
    .msg("'틂'이 올바른 표현입니다.").build(),

    *rule().id("MIF_명사형전성어미_앎")
    .tag_form(Tag.일반명사, "알음")
    .NOT(form("알음")).context()
    .msg("'앎'이 올바른 표현입니다.").build(),

    *rule().id("MIF_게끔")
    .tag_form(Tag.연결어미, "겠끔")
    .msg("'~게끔'이 올바른 표현입니다.").build(),

    *rule().id("MIF_개다")
    .tag_form(Tag.동사, "개이")
    .any()
    .msg('\'merge(("개", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

        *rule().id("MIF_개다_SUP").sup(2)
        .tags({Tag.보조사, Tag.관형사형전성어미}).context()
        .tag_form(Tag.동사, "개이")
        .any().build(),
    
    *rule().id("MIF_되~")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .AND(tag(Tag.연결어미), forms({"서"}))
    .msg("'돼{form[1]}'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("MIF_돼_되로 끝나는 문장")
    .tag(Tag.연결어미).context()
    .tag_form(Tag.동사, "되")
    .NOT(longer(0)).context()
    .msg("'돼'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_되어")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("여"))
    .msg("'되어'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_되며")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag_form(Tag.연결어미, "으며")
    .msg("'되며'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_되야")
    .tag_form(Tag.동사, "되")
    .tag_form(Tag.연결어미, "야")
    .msg("'돼야'가 올바른 표현입니다.").build(),

    *rule().id("MIF_되라고")
    .tag_form(Tag.동사, "되")
    .tag_form(Tag.종결어미, "어")
    .tag_form(Tag.인용격조사, "라고")
    .msg("'되라고'의 오타가 아닌가요?").build(),

    *rule().id("MIF_되라고_2")
    .tag_form(Tag.동사, "되")
    .tag_form(Tag.종결어미, "어라")
    .tag_form(Tag.인용격조사, "고")
    .msg("'되라고'의 오타가 아닌가요?").build(),

    *rule().id("MIF_된")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag_form(Tag.연결어미, "은")
    .msg("'된'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_되+용언")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tags(TagGroup.용언).context()
    .msg("'돼'가 올바른 표현입니다.").build(),

    *rule().id("MIF_되+명사")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tags({Tag.일반명사, Tag.고유명사}).context()
    .msg("'돼'가 올바른 표현입니다.").build(),

    *rule().id("MIF_돼+연결어미")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag_form(Tag.연결어미, "어")
    .AND(tag(Tag.긍정지정사), length(0)).opt()
    .AND(tags(TagGroup.어미 - {Tag.종결어미}), NOT(form("다면"))).if_not_spaced()
    .msg("'merge((\"되\", {dtag[0]}), ({dform[2]}, {dtag[2]}))'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_되_종결어미")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag_form(Tag.종결어미, "요").if_not_spaced()
    .msg("'merge((\"되\", {dtag[0]}), (\"어\", \"연결어미\"), ({dform[1]}, {dtag[1]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),

    *rule().id("MIF_되_연결어미_용언")
    .tag(Tag.긍정지정사).if_spaced().context()
    .tag_form(Tag.연결어미, "되")
    .tags(TagGroup.용언).if_not_spaced().context()
    .msg("'돼'가 올바른 표현입니다.").build(),

    *rule().id("MIF_되_연결어미로 분석되는 경우")
    .tag_form(Tag.연결어미, "되")
    .tags(TagGroup.용언).if_not_spaced().context()
    .msg("'돼'가 올바른 표현입니다.").build(),

    *rule().id("MIF_되+일반부사")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag(Tag.일반부사).context()
    .msg("'돼'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_되+숫자")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag(Tag.숫자).context()
    .msg("'돼'가 올바른 표현입니다.").build(),    

    *rule().id("MIF_되+닫는부호")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag(Tag.닫는부호).context()
    .msg("'돼'가 올바른 표현입니다.").build(),    

    *rule().id("MIF_되+어+다면")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.연결어미, "다면").if_not_spaced()
    .msg("'되었다면'의 오타가 아닌가요?").build(),

    *rule().id("MIF_되어 있다")
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("되"))
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.선어말어미, "었").if_spaced()
    .msg("'되어 있다'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_맴돌다")
    .tag_form(Tag.동사, "멤돌")
    .msg("'맴돌다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_ㅅ받침_우") # '쏟아부우면' 같은 경우
    .AND(tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용}), batchim("ᆺ"))
    .tag_form(Tag.연결어미, "우")
    .tags({Tag.연결어미, Tag.종결어미})
    .msg('\'merge(({dform[0]}, {dtag[0]}), ({dform[2]}, {dtag[2]}))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("MIF_EC어_NNB수")
    .tags({Tag.동사, Tag.동사규칙활용, Tag.동사불규칙활용})
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.의존명사, "수").context().if_not_spaced()
    .tags({Tag.보조사, Tag.형용사}).context()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆯ", "관형사형전성어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("MIF_높이다")
    .tag_form(Tag.동사, "높히")
    .msg("'높이다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_드높이다")
    .tag_form(Tag.형용사, "드높")
    .tag_form(Tag.연결어미, "히")
    .msg("'드높이다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_붙이다_1")
    .tag_form(Tag.동사, "붙")
    .tag_form(Tag.동사, "치")
    .msg("'붙이다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_붙이다_2")
    .tag_form(Tag.동사, "붙히")
    .msg("'붙이다' 또는 '부치다'의 오타가 아닌가요?")
    .detail("'맞닿다'의 의미로는 '붙이다', '물건을 보내다'의 의미로는 '부치다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_붙이다_3")
    .tag_form(Tag.동사, "붙")
    .tag_form(Tag.연결어미, "히")
    .msg("'붙이다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_~자말자")
    .tag_form(Tag.연결어미, "자").context()
    .tag_form(Tag.보조용언, "말").if_not_spaced()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("자")).context()
    .msg("'~자마자'가 올바른 표현입니다.").build(),

    *rule().id("MIF_씌어지다")
    .tag_form(Tag.동사, "씌어지")
    .msg("'쓰다'의 이중 피동 표현 또는 '씌워지다'의 오타가 아닌가요?")
    .detail("'쓰다'라면 '쓰이다' 또는 '써지다'로 쓰기를 권장합니다.").build(),

    *rule().id("MIF_씌어지다_2")
    .tag_form(Tag.동사, "씌")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .msg("'쓰다'의 이중 피동 표현 또는 '씌워지다'의 오타가 아닌가요?")
    .detail("'쓰다'라면 '쓰이다' 또는 '써지다'로 쓰기를 권장합니다.").build(),

    *rule().id("MIF_관형사형전성어미_은")
    .AND(tag(Tag.동사), forms({"꼬"}))
    .tag_form(Tag.연결어미, "은")
    .msg('\'merge(({form[0]}, "동사"), ("ᆫ", "관형사형전성어미"))\'이 올바른 표현입니다.').build(),

    *rule().id("MIF_관형사형전성어미_은_2")
    .tag_form(Tag.일반명사, "꼬은")
    .msg('\'꼰\'이 올바른 표현입니다.').build(),
    
    *rule().id("MIF_거르다")
    .tag_form(Tag.동사, "걸르")
    .msg("'거르다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_피우다")
    .AND(tag(Tag.일반명사), forms(피우다_TARGETS)).context()
    .any().context().opt()
    .any().context().opt()
    .any().context().opt()
    .any().context().opt()
    .AND(tag(Tag.동사), forms({"피", "펴"})).if_spaced()
    .msg("'{form[0]}batchim(\"을\", \"를\") 피우다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_피우다_2")
    .AND(tag(Tag.동사), forms({"피", "펴"})).if_spaced()
    .any().context().opt()
    .any().context().opt()
    .any().context().opt()
    .any().context().opt()
    .AND(tag(Tag.일반명사), forms(피우다_TARGETS)).context()        
    .msg("'{form[1]}batchim(\"을\", \"를\") 피우다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_피우다_3")
    .tag_form(Tag.동사, "피")
    .tag_form(Tag.연결어미, "고")
    .tag_form(Tag.동사, "들어오").context()
    .msg("'피우고'가 올바른 표현입니다.").build(),

    *rule().id("MIF_펴다")
    .AND(tag(Tag.일반명사), forms(펴다_TARGETS)).context()
    .any().context().opt()
    .any().context().opt()
    .tag_form(Tag.동사, "피").if_spaced()
    .msg("'{form[0]}batchim(\"을\", \"를\") 펴다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_메다")
    .AND(tag(Tag.일반명사), forms({"총대", "가방"})).context()
    .any().context().opt()
    .any().context().opt()
    .tag_form(Tag.동사, "매")
    .msg("'{form[0]}batchim(\"을\", \"를\") 메다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_매다")
    .AND(tag(Tag.일반명사), forms({"목도리", "벨트", "안전벨트"})).context()
    .any().context().opt()
    .any().context().opt()
    .tag_form(Tag.동사, "메")
    .msg("'{form[0]}batchim(\"을\", \"를\") 매다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_꽂다")
    .AND(tag(Tag.일반명사), forms({"빨대", "칼"})).context()
    .any().context().opt()
    .any().context().opt()
    .tag_form(Tag.동사불규칙활용, "꼽")
    .msg("'{form[0]}batchim(\"을\", \"를\") 꽂다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_꽂히다")
    .AND(tag(Tag.일반명사), forms({"빨대", "칼"})).context()
    .any().context().opt()
    .any().context().opt()
    .tag_form(Tag.동사, "꼽히")
    .msg("'{form[0]}batchim(\"이\", \"가\") 꽂히다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_느라")
    .tag_form(Tag.종결어미, "느냐")
    .tag(Tag.일반명사).context()
    .tag(Tag.형용사파생접미사).context()
    .tag_form(Tag.선어말어미, "었").context()
    .msg("'느라'가 올바른 표현입니다.").build(),

    *rule().id("MIF_~려가다시피")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어다가")
    .tag_form(Tag.일반명사, "시").if_not_spaced()
    .tag_form(Tag.일반명사, "피").if_not_spaced()
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("어", "연결어미"))가다시피\'의 오타가 아닌가요?').build(),

    *rule().id("MIF_이었_1")
    .tag_form(Tag.긍정지정사, "이")
    .tag_form(Tag.선어말어미, "였")
    .msg("'이었다'로 써야 합니다.")
    .build(),

    *rule().id("MIF_이었_2")
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.동사, "이").if_not_spaced()
    .tag_form(Tag.선어말어미, "었")
    .msg("'이었'이 올바른 표현입니다.").build(),

    *rule().id("MIF_잖아요")
    .tags({Tag.동사, Tag.형용사}).context()
    .AND(tags({Tag.동사, Tag.동사파생접미사, Tag.형용사파생접미사}), form("하")).if_not_spaced().context()
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "않")
    .msg("'잖'의 오타가 아닌가요?").build(),

    *rule().id("MIF_아니었")
    .tag_form(Tag.부정지정사, "아니")
    .tag_form(Tag.선어말어미, "였")
    .msg("'아니었'이 올바른 표현입니다.")
    .build(),

    *rule().id("MIF_아니에요")
    .tag(Tag.부정지정사)
    .AND(tags({Tag.종결어미, Tag.연결어미}), form("예요"))
    .msg("'아니에요'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_아니어서")
    .tag(Tag.부정지정사)
    .tag_form(Tag.연결어미, "여서")
    .msg("'아니어서'가 올바른 표현입니다.").build(),

    *rule().id("MIF_아니여도")
    .tag(Tag.부정지정사)
    .tag_form(Tag.연결어미, "여")
    .tag_form(Tag.보조사, "도")
    .msg("'아니어도'가 올바른 표현입니다.").build(),

    *rule().id("MIF_에요")
    .AND(any_batchim(), NOT(tag(Tag.닫는부호)))
    .tag_form(Tag.긍정지정사, "이")
    .tag_form(Tag.종결어미, "예요")
    .msg("'~이에요'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_예요")
    .tag_form(Tag.일반부사, "별로").context()
    .tag_form(Tag.긍정지정사, "이")
    .tag_form(Tag.종결어미, "에요")
    .msg("'예요'가 올바른 표현입니다.").build(),

    *rule().id("MIF_띄다")
    .tag_form(Tag.동사, "띄")
    .AND(tag(Tag.동사), forms({"일", "이"})).if_not_spaced()
    .tag_form(Tag.연결어미, "려고")
    .msg("'띄려고'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_었은")
    .tags(TagGroup.용언)
    .tag_form(Tag.선어말어미, "었")
    .tag_form(Tag.관형사형전성어미, "은")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"), ("을", "관형사형전성어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("MIF_되던")
    .tag_form(Tag.동사파생접미사, "되")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반부사, "더").if_not_spaced()
    .tag_form(Tag.보조사, "ᆫ")
    .msg("'되던'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_같아")
    .tag_form(Tag.형용사, "같")
    .tag_form(Tag.종결어미, "애")
    .msg("'같아'가 올바른 표현입니다.").build(),

    *rule().id("MIF_엎드려")
    .tag_form(Tag.일반명사, "엎드러")
    .msg("'엎드려'의 오타가 아닌가요?").build(),

    *rule().id("MIF_저질러도")
    .tag_form(Tag.동사, "저지르")
    .tag_form(Tag.연결어미, "이")
    .tag_form(Tag.연결어미, "어도")
    .msg("'저질러도'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_해도")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하")
    .tag_form(Tag.연결어미, "도")
    .msg("'해도'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_가냘프다")
    .tag_form(Tag.일반명사, "가냘")
    .tag_form(Tag.동사, "푸").if_not_spaced()
    .any()
    .msg('\'merge(("갸냘프", "형용사"), ({dform[2]}, {dtag[2]}))\'의 오타가 아닌가요?').build(),
    
    *rule().id("MIF_휩쓸려")
    .tag_form(Tag.동사, "휩쓸")
    .tag_form(Tag.연결어미, "여")
    .msg("'휩쓸려'가 올바른 표현입니다.").build(),

    *rule().id("MIF_~해 뒀던 것")
    .tag_form(Tag.선어말어미, "었").context()
    .tag_form(Tag.연결어미, "건")
    .tag_form(Tag.의존명사, "것").context()
    .msg("'던'의 오타가 아닌가요?").build(),

    *rule().id("MIF_한 맺힌")
    .form("한").context()
    .tag_form(Tag.동사, "맺")
    .tag_form(Tag.관형사형전성어미, "은")
    .msg("'맺힌'의 오타가 아닌가요?").build(),

    *rule().id("MIF_즐겨워하다")
    .tag_form(Tag.동사, "즐기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반명사, "워")
    .msg("'즐거워' 또는 '즐겨'의 오타가 아닌가요?").build(),

    *rule().id("MIF_확고히")
    .tag_form(Tag.어근, "확고")
    .tag_form(Tag.부사파생접미사, "이").if_not_spaced()
    .msg("'확고히'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_왜냐면").rank(2)
    .tag_form(Tag.일반부사, "왜")
    .tag(Tag.긍정지정사)
    .tag_form(Tag.연결어미, "나면")
    .msg("'왜냐면'의 오타가 아닌가요?").build(),

    *rule().id("MIF_연달은")
    .tag_form(Tag.일반명사, "연")
    .tag_form(Tag.관형사, "다른").if_not_spaced()
    .msg("'연속되다'의 의미로는 '연달은'이 올바른 표현입니다.").build(),

    *rule().id("MIF_꼴사나운").rank(2)
    .tag_form(Tag.일반명사, "꼴")
    .tag_form(Tag.동사, "사").if_not_spaced()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "나오")
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg("'꼴사나운'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_끼어들다")
    .tag_form(Tag.동사, "끼이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "들")
    .msg("'끼어들다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_날카로워").rank(2)
    .form("날카")
    .tag_form(Tag.부사격조사, "로")
    .tag_form(Tag.동사, "오")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지").if_not_spaced().context()
    .msg("'날카로워'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_~잡시고")
    .tags(TagGroup.용언)
    .tag_form(Tag.일반명사, "잡")
    .tag_form(Tag.형용사, "시")
    .tag_form(Tag.연결어미, "고")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("자", "연결어미"), ("ᆸ시고", "연결어미"))\'는 비표준어이므로 \'merge(({dform[0]}, {dtag[0]}), ("자고", "연결어미"))\'로 쓸 것을 권장합니다.').build(),

    *rule().id("MIF_~잡시고_2")
    .tags(TagGroup.용언)
    .tag_form(Tag.종결어미, "자")
    .tag(Tag.긍정지정사).opt()
    .tag_form(Tag.연결어미, "ᆸ시고")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("자", "연결어미"), ("ᆸ시고", "연결어미"))\'는 비표준어이므로 \'merge(({dform[0]}, {dtag[0]}), ("자고", "연결어미"))\'로 쓸 것을 권장합니다.').build(),

    *rule().id("MIF_~잡시고_3")
    .tag_form(Tag.동사, "하")
    .tag_form(Tag.연결어미, "자고")
    .tag_form(Tag.동사, "하")
    .tag_form(Tag.연결어미, "ᆸ시고")
    .msg("''하잡시고', '합시고'는 비표준어이므로 '하자고'로 쓸 것을 권장합니다.").build(),
    
    *rule().id("MIF_놓은")
    .tags(TagGroup.용언).context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.동사, "놀").if_not_spaced()
    .tag_form(Tag.관형사형전성어미, "ᆫ")
    .msg('\'놓은\'의 오타가 아닌가요?').build(),
    
    *rule().id("MIF_데다가").rank(2)
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.의존명사, "데").context()
    .form("다").context()
    .form("다").if_not_spaced()
    .msg("'데다가'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_데다가_2").rank(2)
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.의존명사, "데").context()
    .form("다").context()
    .tag_form(Tag.보조사, "다가").if_not_spaced()
    .msg("'데다가'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_바뀌었")
    .tag_form(Tag.동사, "바뀌")
    .tag_form(Tag.선어말어미, "였")
    .msg("'바뀌었'이 올바른 표현입니다.").build(),

    *rule().id("MIF_바뀌었_2")
    .tag_form(Tag.동사, "바뀌")
    .tag_form(Tag.긍정지정사, "이")
    .tag_form(Tag.선어말어미, "었")
    .msg("'바뀌었'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_용언+은")
    .tags(TagGroup.용언)
    .tag_form(Tag.관형사형전성어미, "운")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("은", "관형사형전성어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("MIF_떨어져도")
    .tag_form(Tag.동사, "떨")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.관형사, "저").if_not_spaced()
    .tag_form(Tag.보조사, "도")
    .msg("'떨어져도'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_자마자")
    .tags(TagGroup.용언 | {Tag.동사파생접미사})
    .tag_form(Tag.연결어미, "지")
    .tag_form(Tag.보조용언, "말")
    .tag_form(Tag.종결어미, "어")
    .tag_form(Tag.연결어미, "자")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("자마자", "연결어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("MIF_~길래")
    .tag_form(Tag.연결어미, "길레")
    .msg("'길래'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_아파서")
    .tag_form(Tag.감탄사, "아")
    .tag_form(Tag.동사, "푸").if_not_spaced()
    .tag_form(Tag.연결어미, "어서")
    .msg("'아파서'의 오타가 아닌가요?").build(),

    *rule().id("MIF_움츠러들다").rank(2)
    .tag_form(Tag.동사, "움츠리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "들").if_not_spaced().context()
    .msg("'움츠러들다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_거머쥐다")
    .tag_form(Tag.동사, "거머주")
    .any()
    .msg('\'merge(("거머쥐", "동사"), ({dform[1]}, {dtag[1]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("MIF_퍼붓다")
    .tag_form(Tag.동사, "푸")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사규칙활용, "붇")
    .msg("'퍼붓다'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_없이")
    .tag_form(Tag.형용사, "없")
    .tag_form(Tag.의존명사, "시").if_not_spaced()
    .msg("'없이'의 오타가 아닌가요?").build(),

    *rule().id("MIF_어두워지다")
    .tag_form(Tag.동사, "어두어지")
    .any()
    .msg('\'어두워merge(("지", "보조용언"), ({dform[1]}, {dtag[1]}))\'의 오타가 아닌가요?').build(),

    *rule().id("MIF_마주치자").rank(2)
    .tag_form(Tag.일반부사, "마주")
    .tag_form(Tag.동사파생접미사, "하").if_not_spaced()
    .tag_form(Tag.연결어미, "지").if_not_spaced()
    .tag_form(Tag.의존명사, "차").if_not_spaced()
    .msg("'마주치자'의 오타가 아닌가요?").build(),

    *rule().id("MIF_졌습니다").rank(2)
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.일반명사, "젔")
    .tag_form(Tag.종결어미, "습니다").context()
    .msg("'졌'의 오타가 아닌가요?").build(),

    *rule().id("MIF_사라졌다") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "사라젔")
    .msg("'사라졌'의 오타가 아닌가요?").build(),

    *rule().id("MIF_사라졌다_2")
    .form("사라젔다")
    .msg("'사라졌다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_끌어들이다")
    .tag_form(Tag.동사, "끌")
    .tag_form(Tag.연결어미, "여")
    .tag_form(Tag.동사, "들이")
    .msg("'끌어들이다'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_가르처")
    .tag_form(Tag.일반명사, "가르처")
    .msg("'가르쳐'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_없는")
    .AND(tags({Tag.형용사, Tag.보조용언}), form("없"))
    .tag_form(Tag.대명사, "느").if_not_spaced()
    .msg("'없는'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_형용사+게")
    .tag(Tag.형용사)
    .tag_form(Tag.동사, "개").if_not_spaced()
    .msg('\'merge(({dform[0]}, "형용사"), ("게", "연결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("MIF_맑게") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "맑개")
    .msg("'맑게'의 오타가 아닌가요?").build(),

    *rule().id("MIF_드물게")
    .form("드")
    .form("물개").if_not_spaced()
    .msg("'드물게'의 오타가 아닌가요?").build(),

    *rule().id("MIF_드물게_2")
    .tag_form(Tag.동사, "드물")
    .tag_form(Tag.관형사형전성어미, "ᆯ")
    .tag_form(Tag.의존명사, "개").if_not_spaced()
    .msg("'드물게'의 오타가 아닌가요?").build(),

    *rule().id("MIF_치켜세우다")
    .tag_form(Tag.동사, "치키")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "세")
    .tag_form(Tag.선어말어미, "었")
    .msg("'치켜세웠'이 올바른 표현입니다.").build(),
    
    *rule().id("MIF_~냐며")
    .tag_form(Tag.선어말어미, "겠")
    .tag_form(Tag.연결어미, "나")
    .tag_form(Tag.연결어미, "며")
    .msg("'겠냐며'의 오타가 아닌가요?").build(),

    *rule().id("MIF_주워 오다")
    .tag_form(Tag.동사, "주")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "오")
    .msg("'주워 오다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_제치다").rank(2)
    .AND(tags({Tag.일반명사, Tag.체언접두사}), form("재"))
    .tag_form(Tag.동사, "치").if_not_spaced()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "두").context()
    .msg("'제치다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_겪다")
    .tags(TagGroup.조사).context()
    .tag_form(Tag.일반명사, "격")
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("는다")).context()
    .msg("'겪다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_그래도")
    .tag_form(Tag.일반명사, "그레")
    .tag_form(Tag.보조사, "도").if_not_spaced()
    .msg("'그래도'의 오타가 아닌가요?").build(),

    *rule().id("MIF_솟다")
    .tag_form(Tag.동사불규칙활용, "솓")
    .msg("'솟다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_띄워주다")
    .tag_form(Tag.동사, "띄")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주").context()
    .msg("'띄워'가 올바른 표현입니다.").build(),

    *rule().id("MIF_마침네")
    .tag_form(Tag.일반부사, "마침")
    .tag_form(Tag.관형사, "네").if_not_spaced()
    .msg("'마침내'의 오타가 아닌가요? '마침 너의'의 의미라면 '마침 네'로 띄어 써야 합니다.").build(),

    *rule().id("MIF_있다").rank(2)
    .tag(Tag.관형사형전성어미).context()
    .tag_form(Tag.의존명사, "수").context()
    .tag(Tag.긍정지정사).context()
    .tag_form(Tag.선어말어미, "았")
    .tag(Tag.종결어미).context()
    .msg("'있다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~케")
    .tag(Tag.일반명사)
    .tag_form(Tag.동사, "캐").if_not_spaced()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "하").context()
    .msg("'{dform[0]}케'의 오타가 아닌가요?").build(),

    *rule().id("MIF_연상케")
    .tag_form(Tag.일반명사, "연상캐")
    .tag_form(Tag.동사, "하").context()
    .tag(Tag.관형사형전성어미).context()
    .msg("'{dform[0]}케'의 오타가 아닌가요?").build(),

    *rule().id("MIF_늦춰 주다").rank(2)
    .tag_form(Tag.형용사, "늦")
    .tag_form(Tag.일반명사, "처").if_not_spaced()
    .tag_form(Tag.동사, "주").context()
    .msg("'늦춰'가 올바른 표현입니다.").build(),

    *rule().id("MIF_으로는")
    .tag_form(Tag.일반명사, "체급").context()
    .tag_form(Tag.주격조사, "이")
    .tag_form(Tag.부사격조사, "로")
    .tag_form(Tag.보조사, "는")
    .msg("'으로는'의 오타가 아닌가요?").build(),

    *rule().id("MIF_~라고")
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.보조용언, "달").context()
    .tag_form(Tag.종결어미, "라")
    .tag_form(Tag.의존명사, "거").if_not_spaced()
    .msg("'라고'의 오타가 아닌가요?").build(),

    *rule().id("MIF_싣다")
    .AND(tag(Tag.부사격조사), forms({"에", "에다", "에다가"})).context()
    .tag_form(Tag.일반명사, "실")
    .tag_form(Tag.종결어미, "는다")
    .msg("'싣는다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_놓는다_논다")
    .tag_form(Tag.동사, "보내").context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.동사, "놀")
    .tag_form(Tag.종결어미, "ᆫ다")
    .msg("'둔다'의 의미라면 '놓는다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_놓은_논")
    .tag_form(Tag.동사, "보내").context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.일반명사, "논")
    .tag(Tag.일반명사).context()
    .msg("'둔'의 의미라면 '놓은'이 올바른 표현입니다.").build(),

    *rule().id("MIF_망설이다")
    .tag_form(Tag.동사, "망설히")
    .msg("'망설이다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_빡세다")
    .tag_form(Tag.일반부사, "빡")
    .tag_form(Tag.동사, "새").if_not_spaced()
    .msg("'빡세다'의 오타가 아닌가요?").build(),

    *rule().id("MIF_아니꼽다").rank(2)
    .form("아니")
    .tag_form(Tag.동사, "꼬오")
    .tag(Tag.연결어미)
    .msg('\'merge(("아니꼽", "형용사규칙활용"), ({dform[2]}, "연결어미"))\'batchim("이", "가") 올바른 표현입니다.').build(),

    *rule().id("MIF_쥐여 주다")
    .tag_form(Tag.동사, "쥐")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주")
    .msg("'쥐게 하다'의 의미라면 '쥐여 주다'가 올바른 표현입니다. '쥐어서 주다'인 경우 무시해 주세요.").build(),

    *rule().id("MIF_가져오다").rank(2)
    .tag_form(Tag.일반명사, "가저")
    .tag_form(Tag.동사, "오").if_not_spaced()
    .msg("'가져오다'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_옥죄이다")
    .tag_form(Tag.동사, "옥죄이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'옥조여merge((\"지\", \"보조용언\"), ({dform[3]}, {dtag[3]}))'batchim(\"이\", \"가\") 올바른 표현입니다.").build(),
    
    *rule().id("MIF_놔두다")
    .tag_form(Tag.연결어미, "지").context()
    .tag_form(Tag.보조용언, "않").context()
    .tag_form(Tag.연결어미, "고").context()
    .tag_form(Tag.보조용언, "나")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "두")
    .tag_form(Tag.연결어미, "면").context()
    .msg("'놔두다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_끊기다")
    .tag_form(Tag.동사, "끊")
    .tag_form(Tag.동사, "키").if_not_spaced()
    .tag(Tag.연결어미)
    .msg("'끊기다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_되새기다").rank(2)
    .tag_form(Tag.동사, "되")
    .tag_form(Tag.형용사, "세")
    .tag_form(Tag.명사형전성어미, "기")
    .tag_form(Tag.보조사, "ᆫ").context()
    .AND(tag_form(Tag.보조용언, "하"), length(0)).context()
    .tag_form(Tag.종결어미, "다").context()
    .msg("'되새기다'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_줄어들다").rank(2) # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "줄아")
    .tag_form(Tag.동사, "들").if_not_spaced()
    .msg("'줄어들다'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_끝마치다").rank(2)
    .tag_form(Tag.일반명사, "끝")
    .tag_form(Tag.동사, "마추").if_not_spaced()
    .any()
    .msg('\'merge(("끝마치", "동사"), ({dform[2]}, {dtag[2]}))\'batchim("이", "가") 올바른 표현입니다.').build(),
    
    *rule().id("MIF_내리꽂다")
    .tag_form(Tag.동사, "내리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반명사, "꽃").if_not_spaced()
    .tags(TagGroup.어미).if_not_spaced()
    .msg("'내리꽂다'가 올바른 표현입니다.").build(),
    
    *rule().id("MIF_내리꽂다_2")
    .tag_form(Tag.동사, "내리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.동사, "꽂").if_not_spaced()
    .msg("'내리꽂다'가 올바른 표현입니다.").build(),

    *rule().id("MIF_버리다")
    .tag_form(Tag.일반명사, "버렀")
    .tags({Tag.연결어미, Tag.종결어미})
    .msg('\'merge(("버리", "동사"), ("었", "선어말어미"), ({dform[1]}, {dtag[1]}))\'의 오타가 아닌가요?').build(),

    *rule().id("MIF_보다가") # OOV 탐지에 맡김
    .form("보디기")
    .msg("'보다가'의 오타가 아닌가요?").build(),

    *rule().id("MIF_만져줘야")
    .form("만")
    .tag_form(Tag.동사, "주").if_not_spaced()
    .tag_form(Tag.연결어미, "어").if_overlapped()
    .tag_form(Tag.보조용언, "주").if_not_spaced()
    .tag_form(Tag.연결어미, "어야").if_overlapped()
    .msg("'만져줘야'의 오타가 아닌가요?").build(),

    *rule().id("MIF_선어말어미_졌")
    .tag_form(Tag.형용사파생접미사규칙활용, "롭").context()
    .tag_form(Tag.연결어미, "어").context()
    .tag_form(Tag.일반명사, "젔").if_not_spaced()
    .tag(Tag.연결어미).context()
    .msg("'졌'의 오타가 아닌가요?").build(),

    *rule().id("MIF_미치다_미쳐")
    .tag_form(Tag.일반부사, "미처")
    .tag_form(Tag.동사, "버리").context()
    .AND(tags({Tag.연결어미, Tag.종결어미}), form("어")).context()
    .msg("'미쳐'의 오타가 아닌가요?").build(),

    *rule().id("MIF_시키다_시켰").rank(2)
    .tag(Tag.일반명사).context()
    .tag_form(Tag.의존명사, "시").if_not_spaced()
    .tag_form(Tag.형용사, "크").if_not_spaced()
    .tag_form(Tag.선어말어미, "었").if_overlapped()
    .tags({Tag.연결어미, Tag.종결어미}).context()
    .msg("'시켰'의 오타가 아닌가요?").build(),

    *rule().id("MIF_나인들")
    .tag_form(Tag.의존명사, "내")
    .tag(Tag.긍정지정사).if_overlapped()
    .tag_form(Tag.연결어미, "ᆫ들")
    .msg("'난들'이 올바른 표현입니다.").build(),

    *rule().id("MIF_라고만")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.일반명사, "로고").if_not_spaced()
    .tag_form(Tag.보조사, "만")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("라고", "연결어미"))만\'의 오타가 아닌가요?').build(),

    *rule().id("MIF_으러")
    .tags(TagGroup.용언)
    .tag_form(Tag.부사격조사, "으로")
    .msg("'merge(({dform[0]}, {dtag[0]}), (\"으러\", \"연결어미\"))'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_달까") # OOV 탐지에 맡김
    .form("같달가")
    .msg("'같달까'의 오타가 아닌가요?").build(),
    
    *rule().id("MIF_쳐다보다")
    .tag_form(Tag.동사, "치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "나").if_not_spaced()
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "보").if_not_spaced()
    .msg("'쳐다보다'의 오타가 아닌가요?").build(),
]

_JOSA = [
    *rule().id("JOSA_으로")
    .AND(tags(JOSA_TARGETS), OR(no_batchim(), batchim("ᆯ")))
    .tag_form(Tag.부사격조사, "으로")
    .msg('받침이 없거나 ㄹ로 끝나는 명사에는 \'로\'를 사용해야 합니다. \'{dform[0]}로\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_으로_괄호")
    .AND(tags(JOSA_TARGETS), OR(no_batchim(), batchim("ᆯ")))
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.부사격조사, "으로")
    .msg('받침이 없거나 ㄹ로 끝나는 명사에는 \'로\'를 사용해야 합니다. \'{dform[0]}로\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_로")
    .AND(tags(JOSA_TARGETS), AND(any_batchim(), NOT(batchim("ᆯ"))))
    .tag_form(Tag.부사격조사, "로")
    .msg('ㄹ이 아닌 받침으로 끝나는 명사에는 \'으로\'를 사용해야 합니다. \'{dform[0]}으로\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_로")
    .AND(tags(JOSA_TARGETS), AND(any_batchim(), NOT(batchim("ᆯ"))))
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.부사격조사, "로")
    .msg('ㄹ이 아닌 받침으로 끝나는 명사에는 \'으로\'를 사용해야 합니다. \'{dform[0]}으로\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_을")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.목적격조사, "을")
    .msg('받침 없는 명사에는 \'를\'을 사용해야 합니다. \'{dform[0]}를\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_을_괄호")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.목적격조사, "을")
    .msg('받침 없는 명사에는 \'를\'을 사용해야 합니다. \'{dform[0]}를\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_를")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.목적격조사, "를")
    .msg('받침 있는 명사에는 \'을\'을 사용해야 합니다. \'{dform[0]}을\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_를_괄호")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.목적격조사, "를")
    .msg('받침 있는 명사에는 \'을\'을 사용해야 합니다. \'{dform[0]}을\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_은_1")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.보조사, "은")
    .msg('받침 없는 명사에는 \'는\'을 사용해야 합니다. \'{dform[0]}는\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_은_2")
    .tag_form(Tag.명사파생접미사, "들").context()
    .tag_form(Tag.관형사형전성어미, "는")
    .msg("'은'의 오타가 아닌가요?").build(),
    
    *rule().id("JOSA_은_괄호")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.보조사, "은")
    .msg('받침 없는 명사에는 \'는\'을 사용해야 합니다. \'{dform[0]}는\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_는")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.보조사, "는")
    .msg('받침 있는 명사에는 \'은\'을 사용해야 합니다. \'{dform[0]}은\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_는_괄호")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.보조사, "는")
    .msg('받침 있는 명사에는 \'은\'을 사용해야 합니다. \'{dform[0]}은\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_이")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.주격조사, "이")
    .msg('받침 없는 명사에는 \'가\'를 사용해야 합니다. \'{dform[0]}가\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_이_괄호")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.주격조사, "이")
    .msg('받침 없는 명사에는 \'가\'를 사용해야 합니다. \'{dform[0]}가\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_가")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.주격조사, "가")
    .msg('받침 있는 명사에는 \'이\'를 사용해야 합니다. \'{dform[0]}이\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_가_괄호")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.주격조사, "가")
    .msg('받침 있는 명사에는 \'이\'를 사용해야 합니다. \'{dform[0]}이\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_과")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.접속조사, "과")
    .msg('받침 없는 명사에는 \'와\'를 사용해야 합니다. \'{dform[0]}와\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_과_괄호")
    .AND(tags(JOSA_TARGETS), no_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.접속조사, "과")
    .msg('받침 없는 명사에는 \'와\'를 사용해야 합니다. \'{dform[0]}와\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_와")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.접속조사, "와")
    .msg('받침 있는 명사에는 \'과\'를 사용해야 합니다. \'{dform[0]}과\'의 오타가 아닌가요?').build(),
    
    *rule().id("JOSA_와_괄호")
    .AND(tags(JOSA_TARGETS), any_batchim())
    .tag_form(Tag.여는부호, "(")
    .any()
    .any().opt()
    .tag_form(Tag.닫는부호, ")")
    .tag_form(Tag.접속조사, "와")
    .msg('받침 있는 명사에는 \'과\'를 사용해야 합니다. \'{dform[0]}과\'의 오타가 아닌가요?').build(),

    *rule().id("JOSA_과와_중복")
    .tag_form(Tag.부사격조사, "과")
    .tag_form(Tag.부사격조사, "와")
    .msg("조사가 중복으로 사용된 것 같습니다.").build(),

    *rule().id("JOSA_와과_중복")
    .tag_form(Tag.부사격조사, "와")
    .tag_form(Tag.부사격조사, "과")
    .msg("조사가 중복으로 사용된 것 같습니다.").build(),
]

_SHIFT_MISS = [
    *rule().id("SHIFT_껐")
    .tag_form(Tag.동사, "끄").if_not_spaced()
    .tag_form(Tag.선어말어미, "었")
    .msg("'껏'의 오타가 아닌가요?").build(),
    
    *rule().id("SHIFT_겠")
    .tag_form(Tag.선어말어미, "겟")
    .msg("'겠'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_셧")
    .tag_form(Tag.선어말어미, "시")
    .tag_form(Tag.선어말어미, "엇")
    .msg("'셨'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_곘")
    .tag_form(Tag.선어말어미, "곘")
    .msg("'겠'의 오타가 아닌가요?").build(),
    
    *rule().id("SHIFT_엇")
    .tags(TagGroup.용언)
    .tag_form(Tag.선어말어미, "엇")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("었", "선어말어미"))\'의 오타가 아닌가요?').build(),
    
    *rule().id("SHIFT_엇_2")
    .AND(tag(Tag.선어말어미), forms({"엇", "었"})).context()
    .tag_form(Tag.선어말어미, "엇")
    .msg("'었'의 오타가 아닌가요?").build(),
    
    *rule().id("SHIFT_의존명사_꺼")
    .tag_form(Tag.의존명사, "꺼")
    .msg("'거'가 올바른 표현입니다.").build(),
    
    *rule().id("SHIFT_꺾다")
    .tag_form(Tag.동사, "꺽")
    .msg("'꺾다'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_따")
    .tag_form(Tag.선어말어미, "었").context()
    .AND(tags({Tag.종결어미, Tag.일반명사}), form("따"))
    .msg("'다'의 오타가 아닌가요?").build(),
    
    *rule().id("SHIFT_계속")
    .tag_form(Tag.일반부사, "게속")
    .msg("'계속'의 오타가 아닌가요?").build(),
    
    *rule().id("SHIFT_~까")
    .tags(TagGroup.용언)
    .tag_form(Tag.연결어미, "ᆯ가")
    .msg('\'merge(({dform[0]}, {dtag[0]}), ("ᆯ까", "연결어미"))\'의 오타가 아닌가요?').build(),

    *rule().id("SHIFT_훨씬")
    .tag_form(Tag.일반부사, "훨신")
    .msg("'훨씬'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_가끔씩")
    .tag_form(Tag.일반부사, "가끔식")
    .msg("'가끔씩'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_쑥스럽다")
    .tag_form(Tag.형용사규칙활용, "쑥쓰럽")
    .msg("'쑥스럽다'가 올바른 표현입니다.").build(),

    *rule().id("SHIFT_끝가지").rank(2)
    .tag_form(Tag.일반명사, "끝")
    .tag_form(Tag.의존명사, "가지").if_not_spaced()
    .msg("'끝까지'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_줄")
    .tag_form(Tag.의존명사, "쭐").if_not_spaced()
    .msg("'줄'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_때")
    .tag(Tag.일반명사).context()
    .tag_form(Tag.동사파생접미사, "하").context()
    .tag_form(Tag.관형사형전성어미, "ᆯ").context()
    .tag_form(Tag.의존명사, "대")
    .tag(Tag.동사).context()
    .tag(Tag.관형사형전성어미).context()
    .msg("'때'의 오타가 아닌가요?").build(),

    *rule().id("SHIFT_달랑")
    .tag_form(Tag.일반부사, "딸랑")
    .tags({Tag.수사, Tag.숫자}).context()
    .msg("'고작'의 의미라면 '달랑'이 올바른 표현입니다.").build(),

    *rule().id("SHIFT_펄쩍")
    .tag_form(Tag.일반부사, "펄쩎")
    .msg("'펄쩍'이 올바른 표현입니다.").build(),

    *rule().id("SHIFT_미심쩍다")
    .tag_form(Tag.일반명사, "미심")
    .tag_form(Tag.동사, "적").if_not_spaced()
    .msg("'미심쩍다'의 오타가 아닌가요?").build(),
]

_Z_CODA = [
    *rule().id("Z_CODA_ᆮ")
    .tag(Tag.종결어미)
    .tag_form(Tag.덧붙은받침, "ᆮ")
    .msg("'{dform[0]}'의 오타가 아닌가요?").build(),
    
    *rule().id("Z_CODA_인사말")
    .tag_form(Tag.일반명사, "인삿말")
    .msg("'인사말'이 올바른 표현입니다.").build(),
    
    *rule().id("Z_CODA_초하룻")
    .tag_form(Tag.의존명사, "초")
    .tag_form(Tag.일반명사, "하룻").if_not_spaced()
    .NOT(form("날")).context()
    .msg("'초하루'가 올바른 표현입니다.").build(),
    
    *rule().id("Z_CODA_결괏값")
    .tag_form(Tag.일반명사, "결과")
    .tag_form(Tag.일반명사, "값")
    .msg("'결괏값'이 올바른 표현입니다.").build(),
    
    *rule().id("Z_CODA_목푯값")
    .tag_form(Tag.일반명사, "목표")
    .tag_form(Tag.일반명사, "값")
    .msg("'목푯값'이 올바른 표현입니다.").build(),

    *rule().id("Z_CODA_수적")
    .tag_form(Tag.일반명사, "숫적")
    .msg("'수적'이 올바른 표현입니다.").build(),
    
    *rule().id("Z_CODA_시곗바늘")
    .tag_form(Tag.일반명사, "시계")
    .tag_form(Tag.일반명사, "바늘")
    .msg("'시곗바늘'이 올바른 표현입니다.").build(),
    
    *rule().id("Z_CODA_귓속").rank(2)
    .tag_form(Tag.일반명사, "귀속")
    .AND(longer(0), NOT(tag_form(Tag.동사파생접미사, "되")), NOT(forms({"장비", "아이템"}))).context()
    .msg("'귀의 안'이라면 '귓속'이 올바른 표현입니다.").build(),

    *rule().id("Z_CODA_~째 날").rank(2)
    .tags({Tag.관형사, Tag.수사})
    .tag_form(Tag.일반명사, "쨋날")
    .msg("'{dform[0]}째 날'이 올바른 표현입니다.").build(),
    
    *rule().id("Z_CODA_바닷속").rank(2)
    .NOT(tags({Tag.관형사형전성어미, Tag.관형사})).context()
    .tag_form(Tag.일반명사, "바다")
    .tag_form(Tag.일반명사, "속")
    .msg("'바닷속'이 올바른 표현입니다.").build(),
]

_RECOMMENDED = [
    *rule().id("RECOMMEND_후술")
    .tag_form(Tag.일반명사, "하술")
    .msg("'하술(下述)'은 비표준어이므로 '후술(後述)'로 쓸 것을 권장합니다.").build(),

    *rule().id("RECOMMEND_내비두다")
    .tag_form(Tag.동사, "내비두")
    .msg("'내비두다'는 비표준어이므로 '내버려두다'로 쓸 것을 권장합니다.").build(),

    *rule().id("RECOMMEND_후달리다")
    .tag_form(Tag.동사, "후달리")
    .msg("'후달리다'는 비표준어이므로 '모자라다' 또는 '부족하다'로 쓸 것을 권장합니다.").build(),

    *rule().id("RECOMMEND_깝죽거리다")
    .tag_form(Tag.동사, "깝치")
    .msg("'깝치다'는 비표준어이므로 '깝죽거리다', '까불다', '나대다'로 쓸 것을 권장합니다.").build(),

    *rule().id("RECOMMEND_낑기다")
    .tag_form(Tag.동사, "낑기")
    .msg("'낑기다'는 비표준어이므로 '끼이다'로 쓸 것을 권장합니다.").build(),

    *rule().id("RECOMMEND_그제야")
    .tag_form(Tag.일반부사, "그제서야")
    .msg("'그제서야'는 비표준어이므로 '그제야'로 쓸 것을 권장합니다.").build(),
]

_NOT_CERTAINS = [
    
]

def rule() -> RuleBuilder:
    return RuleBuilder(SpellErrorType.LOANWORD)

_LOANWORDS = [
    *rule().id("LW_브러시")
    .form("브러쉬")
    .msg("'브러시'가 올바른 표기입니다.").build(),

    *rule().id("LW_스매시")
    .form("스매쉬")
    .msg("'스매시'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_드롭")
    .form("드랍")
    .msg("'드롭(drop)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_배턴")
    .forms({"배톤", "배턴", "바톤"})
    .msg("'배턴' 또는 '바통'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_튀르키예")
    .tag_form(Tag.고유명사, "터키")
    .msg("나라 이름인 경우, '튀르키예'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_타월")
    .tag_form(Tag.일반명사, "타올")
    .msg("'타월'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_수프")
    .tag_form(Tag.일반명사, "스프")
    .msg("'수프(soup)'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_레포트")
    .tag_form(Tag.일반명사, "레포트")
    .msg("'리포트'가 올바른 표기입니다.").build(),

    *rule().id("LW_프러포즈")
    .tag_form(Tag.일반명사, "프로포즈")
    .msg("'프러포즈'가 올바른 표기입니다.").build(),

    *rule().id("LW_칼럼")
    .tag_form(Tag.일반명사, "컬럼")
    .msg("'칼럼'이 올바른 표기입니다.").build(),

    *rule().id("LW_윈도")
    .tag_form(Tag.일반명사, "윈도우")
    .msg("'윈도(window)'가 올바른 표현입니다.").build(),

    *rule().id("LW_마초")
    .tag_form(Tag.일반명사, "마쵸")
    .msg("'마초(macho)'가 올바른 표현입니다.").build(),

    *rule().id("LW_미스터리")
    .tag_form(Tag.일반명사, "미스테리")
    .msg("'미스터리'가 올바른 표현입니다.").build(),

    *rule().id("LW_콜리플라워")
    .tag_form(Tag.일반명사, "컬리플라워")
    .msg("'콜리플라워'가 올바른 표현입니다.").build(),

    *rule().id("LW_크루져")
    .form("크루져")
    .msg("'크루저'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_업그레이드")
    .tag_form(Tag.일반명사, "업그레이")
    .msg("'업그레이드'의 오타가 아닌가요?").build(),

    *rule().id("LW_노멀")
    .tag_form(Tag.일반명사, "노말")
    .msg("'노말(normal)'이 올바른 표기입니다.").build(),

    *rule().id("LW_시리얼")
    .tag_form(Tag.일반명사, "씨리얼")
    .msg("'시리얼'이 올바른 표기입니다.").build(),

    *rule().id("LW_태블릿")
    .tag_form(Tag.일반명사, "테블릿")
    .msg("'태블릿'이 올바른 표기입니다.").build(),

    *rule().id("LW_오마주")
    .tag_form(Tag.일반명사, "오마쥬")
    .msg("'오마주'가 올바른 표기입니다.").build(),

    *rule().id("LW_컨트롤")
    .tag_form(Tag.일반명사, "콘트롤")
    .msg("'컨트롤'이 올바른 표기입니다.").build(),

    *rule().id("LW_블렌딩")
    .tag_form(Tag.일반명사, "블랜딩")
    .msg("'블렌딩'이 올바른 표기입니다.").build(),

    *rule().id("LW_파인애플")
    .tag_form(Tag.일반명사, "파인에플")
    .msg("'파인애플'이 올바른 표기입니다.").build(),

    *rule().id("LW_캡처")
    .tag_form(Tag.일반명사, "캡쳐")
    .msg("'캡처'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_섀도")
    .forms({"셰도", "쉐도"})
    .msg("'섀도(Shadow)'가 올바른 표현입니다.").build(),

    *rule().id("LW_스킨십")
    .tag_form(Tag.일반명사, "스킨쉽")
    .msg("'스킨십'이 올바른 표기입니다.").build(),

    *rule().id("LW_플라스마")
    .forms({"플라즈마", "프라즈마", "프라스마"})
    .msg("'플라스마(Plasma)'가 올바른 표기입니다.").build(),

    *rule().id("LW_버전")
    .tag_form(Tag.일반명사, "버젼")
    .msg("'버전(Version)'이 올바른 표기입니다.").build(),

    *rule().id("LW_아이덴티티")
    .tag_form(Tag.일반명사, "아이덴디티")
    .msg("'아이덴티티(Identity)'가 올바른 표기입니다.").build(),

    *rule().id("LW_투톱")
    .form("투탑")
    .msg("'투톱(two top)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_콘택트")
    .AND(tag(Tag.일반명사), forms({"컨택트", "컨택", "컨텍트", "컨텍"}))
    .msg("'콘택트'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_아이콘택트")
    .AND(tag(Tag.일반명사), forms({"아이컨택트", "아이컨택", "아이컨텍트", "아이컨텍"}))
    .msg("'아이 콘택트(Eye contact)'가 올바른 표기입니다.").build(),

    *rule().id("LW_오리지널")
    .tag_form(Tag.일반명사, "오리지날")
    .msg("'오리지널(Original)'이 올바른 표기입니다.").build(),

    *rule().id("LW_샵/숍")
    .tag_form(Tag.일반명사, "샾")
    .msg("'가게'의 의미라면 '숍(Shop)', '#'의 의미라면 '샤프(Sharp)'가 올바른 표기입니다.").build(),

    *rule().id("LW_페트병")
    .tag_form(Tag.일반명사, "패트")
    .tag_form(Tag.일반명사, "병").if_not_spaced()
    .msg("'페트병'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_비주얼")
    .tag_form(Tag.일반명사, "비쥬얼")
    .msg("'비주얼'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_메뉴")
    .tag_form(Tag.일반명사, "매뉴")
    .msg("'메뉴'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_톱클래스")
    .tag_form(Tag.일반명사, "탑")
    .tag_form(Tag.일반명사, "클래스")
    .msg("'톱클래스'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_다크서클")
    .form("다크써클")
    .msg("'다크서클'이 올바른 표기입니다.").build(),

    *rule().id("LW_점프슈트_1")
    .tag_form(Tag.일반명사, "점프")
    .tag_form(Tag.일반명사, "수트").if_not_spaced()
    .msg("'점프슈트'가 올바른 표기입니다.").build(),

    *rule().id("LW_점프슈트_2")
    .tag_form(Tag.일반명사, "점프")
    .tag_form(Tag.일반명사, "수트").if_spaced()
    .msg("'점프 슈트'가 올바른 표기입니다.").build(),

    *rule().id("LW_센티")
    .tag_form(Tag.의존명사, "센치")
    .msg("'센티'가 올바른 표기입니다.").build(),

    *rule().id("LW_엘리트")
    .tag_form(Tag.일반명사, "앨리트")
    .msg("'엘리트'가 올바른 표기입니다.").build(),

    *rule().id("LW_트래픽")
    .tag_form(Tag.일반명사, "트레픽")
    .msg("'트래픽'의 오타가 아닌가요?").build(),

    *rule().id("LW_매크로")
    .tag_form(Tag.일반명사, "메크로")
    .msg("'매크로'가 올바른 표기입니다.").build(),

    *rule().id("LW_내레이션")
    .AND(tag(Tag.일반명사), forms({"나레이션", "나래이션", "네레이션"}))
    .msg("'내레이션(Narration)'이 올바른 표기입니다.").build(),

    *rule().id("LW_제너레이션")
    .tag_form(Tag.일반명사, "제네레이션")
    .msg("'제너레이션(Gerneration)'이 올바른 표기입니다.").build(),

    *rule().id("LW_해시")
    .tag_form(Tag.일반명사, "해쉬")
    .msg("'해시(Hash)'가 올바른 표기입니다.").build(),

    *rule().id("LW_템")
    .tag_form(Tag.일반명사, "탬")
    .msg("'템(아이템의 준말)'의 오타가 아닌가요?").build(),

    *rule().id("LW_쥬스")
    .tag_form(Tag.일반명사, "쥬스")
    .msg("'주스(Juice)'가 올바른 표기입니다.").build(),

    *rule().id("LW_제스처")
    .tag_form(Tag.일반명사, "재스쳐")
    .msg("'제스처(Gesture)'가 올바른 표기입니다.").build(),

    *rule().id("LW_임팩트")
    .tag_form(Tag.일반명사, "임펙트")
    .msg("'임팩트(Impact)'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_보닛")
    .tag_form(Tag.일반명사, "본네트")
    .msg("'보닛(bonnet)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_앨범")
    .tag_form(Tag.일반명사, "엘범")
    .msg("'앨범(Album)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_센터")
    .tag_form(Tag.일반명사, "샌터")
    .msg("'센터(Center)'가 올바른 표기입니다.").build(),
    
    *rule().id("LW_레벨")
    .tag_form(Tag.일반명사, "레밸")
    .msg("'레벨(Level)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_트램펄린")
    .forms({"트램폴린", "트렘펄린", "트렘폴린"})
    .msg("'트램펄린(Trampolin)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_재킷")
    .forms({"자켓", "자캣"})
    .msg("'재킷(Jacket)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_스택")
    .form("스텍")
    .msg("'스택(Stack)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_소켓")
    .form("소캣")
    .msg("'소켓(Sokect)'이 올바른 표기입니다.").build(),

    *rule().id("LW_이펙트")
    .form("이팩트")
    .msg("'이펙트(Effect)'가 올바른 표기입니다.").build(),

    *rule().id("LW_시니어")
    .tag_form(Tag.일반명사, "시너어")
    .msg("'시니어(Senior)'가 올바른 표기입니다.").build(),

    *rule().id("LW_드레스")
    .form("드래스")
    .msg("'드레스(Dress)'가 올바른 표기입니다.").build(),

    *rule().id("LW_어드레스")
    .form("어드래스")
    .msg("'어드레스(Address)'가 올바른 표기입니다.").build(),

    *rule().id("LW_패러디")
    .form("페러디")
    .msg("'패러디(Parody)'의 오타가 아닌가요?").build(),
    
    *rule().id("LW_메커니즘")
    .form("매커니즘")
    .msg("'메커니즘(Mechanism)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_커맨드")
    .form("커멘드")
    .msg("'커맨드(Command)'가 올바른 표기입니다.").build(),

    *rule().id("LW_키패드")
    .form("키페드")
    .msg("'키패드(Key pad)'가 올바른 표기입니다.").build(),

    *rule().id("LW_벤치마킹")
    .tag_form(Tag.일반명사, "밴치마킹")
    .msg("'벤치마킹(bench-marking)'이 올바른 표기입니다.").build(),

    *rule().id("LW_클래식") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "클레식")
    .msg("'클래식(Classic)'의 오타가 아닌가요?").build(),

    *rule().id("LW_렌더링")
    .tag_form(Tag.일반명사, "랜더링")
    .msg("'렌더링(Rendering)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_엠블럼") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "엠블렘")
    .msg("'엠블럼(Emblem)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_미사일").rank(2)
    .tag_form(Tag.일반명사, "핵").context()
    .tag_form(Tag.명사파생접미사, "마")
    .tag_form(Tag.수사, "사")
    .tag_form(Tag.의존명사, "일")
    .msg("'미사일'의 오타가 아닌가요?").build(),

    *rule().id("LW_휠체어") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "휠채어")
    .msg("'휠체어'의 오타가 아닌가요?").build(),

    *rule().id("LW_카테고리") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "카데고리")
    .msg("'카테고리(Category)'가 올바른 표기입니다.").build(),

    *rule().id("LW_로터리")
    .tag_form(Tag.일반명사, "로타리")
    .msg("'로터리(Rotary)'가 올바른 표기입니다.").build(),

    *rule().id("LW_피겨스케이팅")
    .tag_form(Tag.일반명사, "피규어")
    .tag_form(Tag.일반명사, "스케이팅")
    .msg("'피겨 스케이팅(Figure skating)'이 올바른 표기입니다.").build(),

    *rule().id("LW_커스터드")
    .forms({"카스타드"})
    .msg("'커스터드(Custard)'가 올바른 표기입니다.").build(),

    *rule().id("LW_저지")
    .form("져지")
    .msg("'저지(Jersey)'가 올바른 표기입니다.").build(),

    *rule().id("LW_펌핑") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "펑핌")
    .msg("'펌핑(Pumping)'의 오타가 아닌가요?").build(),

    *rule().id("LW_포르투갈") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "포루투갈")
    .msg("'포르투갈'의 오타가 아닌가요?").build(),
    
    *rule().id("LW_패턴")
    .tag_form(Tag.일반명사, "페턴")
    .msg("'패턴(Pattern)'이 올바른 표기입니다.").build(),
    
    *rule().id("LW_스트레스") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "스트래스")
    .msg("'스트레스(Stress)'가 올바른 표기입니다.").build(),

    *rule().id("LW_컨테이너") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "컨태이너")
    .msg("'컨테이너(Container)'의 오타가 아닌가요?").build(),

    *rule().id("LW_벨트")
    .tag_form(Tag.일반명사, "밸트")
    .msg("'벨트(Belt)'의 오타가 아닌가요?").build(),

    *rule().id("LW_파라미터") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "패러미터")
    .msg("'파라미터(Parameter)'가 올바른 표기입니다.").build(),

    *rule().id("LW_러닝머신")
    .tag_form(Tag.일반명사, "런닝")
    .tag_form(Tag.일반명사, "머신")
    .msg("'러닝머신(Running machine)'이 올바른 표기입니다.").build(),

    *rule().id("LW_스태미나") # OOV 탐지에 맡김
    .tag_form(Tag.일반명사, "스테미나")
    .msg("'스태미나(Stamina)'가 올바른 표기입니다.").build(),

    *rule().id("LW_스테인드글라스")
    .form("스테인")
    .forms({"글라스", "글래스"})
    .msg("'스테인드글라스(Stained glass)'가 올바른 표기입니다.").build(),

    *rule().id("LW_스테인드글라스_2")
    .form("스테인드")
    .forms("글래스")
    .msg("'스테인드글라스(Stained glass)'가 올바른 표기입니다.").build(),

    *rule().id("LW_스페인")
    .form("스폐인")
    .msg("'스페인'의 오타가 아닌가요?").build(),

    *rule().id("LW_피처링")
    .tag_form(Tag.일반명사, "피쳐링")
    .msg("'피처링(Featuring)'이 올바른 표현입니다.").build(),
]

def rule() -> RuleBuilder:
    return RuleBuilder(SpellErrorType.NEED_ML_JUDGE)

_NEED_ML_JUDGE = [
    *rule().id("형상_현상_오타")
    .tag_form(Tag.일반명사, "형상") # '현상'
    .msg("'현상'의 오타가 아닌가요?")
    .build(),

    *rule().id("뺐다_뺏다_오타")
    .tag_form(Tag.동사, "빼")
    .tag_form(Tag.선어말어미, "었")
    .msg("'뺏다'의 오타가 아닌가요?")
    .build(),
    
    *rule().id("붓기_부기_오타")
    .tag_form(Tag.동사규칙활용, "붓")
    .tag_form(Tag.명사형전성어미, "기")
    .msg("'부은 정도'는 '부기'가 올바른 표현입니다.")
    .build(),
    
    *rule().id("아니오_아니요_오타")
    .form("아니")
    .form("오")
    .msg("존대의 의미라면 '아니요'입니다. '아니오'는 하게체의 말투입니다. ('아니라오' 같은 것)")
    .build(),
    
    *rule().id("회수_횟수_오타")
    .form("회수")
    .msg("'횟수(回数)'의 오타가 아닌가요?")
    .build(),

    *rule().id("캐롤_캐럴_오타")
    .tag_form(Tag.고유명사, "캐롤")
    .msg("'캐럴'로 써야 합니다.")
    .build(),
    
    *rule().id("들르다_들리다_오타")
    .tag_form(Tag.동사, "들리")
    .msg("'지나가는 길에 방문하다'의 의미로는 '들르다'가 올바른 표현입니다.").build(),

    *rule().id("쥐여주다_오타")
    .tag_form(Tag.동사, "쥐")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "주")
    .msg("'쥐게 하다'의 의미로는 '쥐여 주다'가 올바른 표현입니다.").build(),
]

SPELL_MISS_ERRORS = [
    *_CERTAINS,
    *_NOT_CERTAINS,
    *_OM,
    *_ADD,
    *_REP,
    *_REP_VERBS,
    *_REP_NNG,
    *_MIF,
    *_JOSA,
    *_SHIFT_MISS,
    *_Z_CODA,
    *_RECOMMENDED,
    *_LOANWORDS
]