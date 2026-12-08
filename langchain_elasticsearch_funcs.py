"""مولّد تلقائياً — مكتبة langchain_elasticsearch لـ APL.

مكتبة langchain_elasticsearch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_elasticsearch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_ELASTICSEARCH_FUNCS = {
    "لانجتشين_يلاستيكسيرتش_تشات_هيستوري_اسينك_يلاستيكسيرتش_تشات_ميساج_هيستوري": "langchain_elasticsearch.chat_history.AsyncElasticsearchChatMessageHistory",
    "لانجتشين_يلاستيكسيرتش_تشات_هيستوري_اسينك_يلاستيكسيرتش_تشات_ميساج_هيستوري_امسح": "langchain_elasticsearch.chat_history.AsyncElasticsearchChatMessageHistory.clear",
    "لانجتشين_يلاستيكسيرتش_تشات_هيستوري_يلاستيكسيرتش_تشات_ميساج_هيستوري": "langchain_elasticsearch.chat_history.ElasticsearchChatMessageHistory",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_ذاكرة_مؤقتة": "langchain_elasticsearch.cache.AsyncElasticsearchCache",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_ذاكرة_مؤقتة_امسح": "langchain_elasticsearch.cache.AsyncElasticsearchCache.clear",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_ذاكرة_مؤقتة_حدّث": "langchain_elasticsearch.cache.AsyncElasticsearchCache.update",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_ذاكرة_مؤقتة_لوكوب": "langchain_elasticsearch.cache.AsyncElasticsearchCache.lookup",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_يمبيدينجس_ذاكرة_مؤقتة": "langchain_elasticsearch.cache.AsyncElasticsearchEmbeddingsCache",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_يمبيدينجس_ذاكرة_مؤقتة_مجيت": "langchain_elasticsearch.cache.AsyncElasticsearchEmbeddingsCache.mget",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_يمبيدينجس_ذاكرة_مؤقتة_مديليت": "langchain_elasticsearch.cache.AsyncElasticsearchEmbeddingsCache.mdelete",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_يمبيدينجس_ذاكرة_مؤقتة_مسيت": "langchain_elasticsearch.cache.AsyncElasticsearchEmbeddingsCache.mset",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_اسينك_يلاستيكسيرتش_يمبيدينجس_ذاكرة_مؤقتة_يلد_مفاتيح": "langchain_elasticsearch.cache.AsyncElasticsearchEmbeddingsCache.yield_keys",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_يلاستيكسيرتش_ذاكرة_مؤقتة": "langchain_elasticsearch.cache.ElasticsearchCache",
    "لانجتشين_يلاستيكسيرتش_ذاكرة_مؤقتة_يلاستيكسيرتش_يمبيدينجس_ذاكرة_مؤقتة": "langchain_elasticsearch.cache.ElasticsearchEmbeddingsCache",
    "لانجتشين_يلاستيكسيرتش_ريتريفيرس_اسينك_يلاستيكسيرتش_ريتريفير": "langchain_elasticsearch.retrievers.AsyncElasticsearchRetriever",
    "لانجتشين_يلاستيكسيرتش_ريتريفيرس_اسينك_يلاستيكسيرتش_ريتريفير_موديل_بوست_ينيت": "langchain_elasticsearch.retrievers.AsyncElasticsearchRetriever.model_post_init",
    "لانجتشين_يلاستيكسيرتش_ريتريفيرس_يلاستيكسيرتش_ريتريفير": "langchain_elasticsearch.retrievers.ElasticsearchRetriever",
    "لانجتشين_يلاستيكسيرتش_ريتريفيرس_يلاستيكسيرتش_ريتريفير_موديل_بوست_ينيت": "langchain_elasticsearch.retrievers.ElasticsearchRetriever.model_post_init",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_BM_25_ستراتيجي": "langchain_elasticsearch.vectorstores.BM25Strategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_BM_25_ستراتيجي": "langchain_elasticsearch.vectorstores.AsyncBM25Strategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_دينس_فيكتور_ستراتيجي": "langchain_elasticsearch.vectorstores.AsyncDenseVectorStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_دينس_فيكتور_سكريبت_سكور_ستراتيجي": "langchain_elasticsearch.vectorstores.AsyncDenseVectorScriptScoreStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_ريتريفال_ستراتيجي": "langchain_elasticsearch.vectorstores.AsyncRetrievalStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_سبارس_فيكتور_ستراتيجي": "langchain_elasticsearch.vectorstores.AsyncSparseVectorStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_يلاستيكسيرتش_ستور": "langchain_elasticsearch.vectorstores.AsyncElasticsearchStore",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_يلاستيكسيرتش_ستور_سيميلاريتي_سيرتش": "langchain_elasticsearch.vectorstores.AsyncElasticsearchStore.similarity_search",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_اسينك_يلاستيكسيرتش_ستور_فروم_تيكستس": "langchain_elasticsearch.vectorstores.AsyncElasticsearchStore.from_texts",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_دينس_فيكتور_ستراتيجي": "langchain_elasticsearch.vectorstores.DenseVectorStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_دينس_فيكتور_سكريبت_سكور_ستراتيجي": "langchain_elasticsearch.vectorstores.DenseVectorScriptScoreStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_ريتريفال_ستراتيجي": "langchain_elasticsearch.vectorstores.RetrievalStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_سبارس_فيكتور_ستراتيجي": "langchain_elasticsearch.vectorstores.SparseVectorStrategy",
    "لانجتشين_يلاستيكسيرتش_فيكتورستوريس_يلاستيكسيرتش_ستور": "langchain_elasticsearch.vectorstores.ElasticsearchStore",
    "لانجتشين_يلاستيكسيرتش_كلينت_إنشاء_اسينك_يلاستيكسيرتش_كلينت": "langchain_elasticsearch.client.create_async_elasticsearch_client",
    "لانجتشين_يلاستيكسيرتش_كلينت_إنشاء_يلاستيكسيرتش_كلينت": "langchain_elasticsearch.client.create_elasticsearch_client",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_اسينك_يلاستيكسيرتش_يمبيدينجس": "langchain_elasticsearch.embeddings.AsyncElasticsearchEmbeddings",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_اسينك_يلاستيكسيرتش_يمبيدينجس_يمبيد_دوكومينتس": "langchain_elasticsearch.embeddings.AsyncElasticsearchEmbeddings.embed_documents",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_اسينك_يلاستيكسيرتش_يمبيدينجس_يمبيد_كويري": "langchain_elasticsearch.embeddings.AsyncElasticsearchEmbeddings.embed_query",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_اسينك_يمبيدينج_سيرفيك": "langchain_elasticsearch.embeddings.AsyncEmbeddingService",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_اسينك_يمبيدينج_سيرفيك_ادابتير": "langchain_elasticsearch.embeddings.AsyncEmbeddingServiceAdapter",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_يلاستيكسيرتش_يمبيدينجس": "langchain_elasticsearch.embeddings.ElasticsearchEmbeddings",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_يمبيدينج_سيرفيك": "langchain_elasticsearch.embeddings.EmbeddingService",
    "لانجتشين_يلاستيكسيرتش_يمبيدينجس_يمبيدينج_سيرفيك_ادابتير": "langchain_elasticsearch.embeddings.EmbeddingServiceAdapter",
}

LANGCHAIN_ELASTICSEARCH_CONSTS = {
}

IMPORT_MODULES = ['langchain_elasticsearch', 'langchain_elasticsearch.cache', 'langchain_elasticsearch.chat_history', 'langchain_elasticsearch.client', 'langchain_elasticsearch.embeddings', 'langchain_elasticsearch.retrievers', 'langchain_elasticsearch.vectorstores']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_elasticsearch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_ELASTICSEARCH_HELP = [
    "# langchain_elasticsearch - مكتبة langchain_elasticsearch للغة APL",
]

_LANGCHAIN_ELASTICSEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_elasticsearch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_ELASTICSEARCH_CONSTS:
        return LANGCHAIN_ELASTICSEARCH_CONSTS[word]
    if word in LANGCHAIN_ELASTICSEARCH_FUNCS:
        return LANGCHAIN_ELASTICSEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_ELASTICSEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_ELASTICSEARCH_TOKEN.sub(_langchain_elasticsearch_replace, text)
