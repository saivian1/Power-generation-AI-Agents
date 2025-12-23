"""
知识库模块
Knowledge Base Module

管理和检索文档知识库，使用ChromaDB作为向量数据库。
"""

import os
from typing import List, Optional
from pathlib import Path

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader,
)
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.schema import Document

from core.config import KnowledgeBaseConfig


class KnowledgeBase:
    """知识库管理类"""
    
    def __init__(self, config: KnowledgeBaseConfig):
        """
        初始化知识库
        
        Args:
            config: 知识库配置
        """
        self.config = config
        self.embeddings = OpenAIEmbeddings(model=config.embedding_model)
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separators=["\n\n", "\n", "。", "！", "？", "；", " ", ""]
        )
        
        # 初始化或加载向量数据库
        self.vectorstore = self._load_or_create_vectorstore()
    
    def _load_or_create_vectorstore(self):
        """加载或创建向量数据库"""
        if os.path.exists(self.config.persist_directory):
            # 加载已有的向量数据库
            return Chroma(
                persist_directory=self.config.persist_directory,
                embedding_function=self.embeddings,
                collection_name=self.config.collection_name
            )
        else:
            # 创建新的向量数据库
            return Chroma(
                persist_directory=self.config.persist_directory,
                embedding_function=self.embeddings,
                collection_name=self.config.collection_name
            )
    
    def add_documents_from_directory(self, directory: str) -> int:
        """
        从目录批量添加文档
        
        Args:
            directory: 文档目录路径
        
        Returns:
            添加的文档数量
        """
        documents = []
        directory_path = Path(directory)
        
        # 支持的文件类型
        supported_extensions = ['.txt', '.pdf', '.docx', '.md']
        
        for file_path in directory_path.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
                try:
                    docs = self.load_document(str(file_path))
                    documents.extend(docs)
                    print(f"已加载文档: {file_path.name}")
                except Exception as e:
                    print(f"加载文档失败 {file_path.name}: {str(e)}")
        
        if documents:
            # 分块
            splits = self.text_splitter.split_documents(documents)
            # 添加到向量数据库
            self.vectorstore.add_documents(splits)
            self.vectorstore.persist()
            return len(splits)
        
        return 0
    
    def load_document(self, file_path: str) -> List[Document]:
        """
        加载单个文档
        
        Args:
            file_path: 文档路径
        
        Returns:
            文档列表
        """
        file_extension = Path(file_path).suffix.lower()
        
        if file_extension == '.txt' or file_extension == '.md':
            loader = TextLoader(file_path, encoding='utf-8')
        elif file_extension == '.pdf':
            loader = PyPDFLoader(file_path)
        elif file_extension == '.docx':
            loader = Docx2txtLoader(file_path)
        else:
            raise ValueError(f"不支持的文件类型: {file_extension}")
        
        return loader.load()
    
    def add_text(self, text: str, metadata: Optional[dict] = None) -> None:
        """
        添加文本到知识库
        
        Args:
            text: 文本内容
            metadata: 元数据
        """
        doc = Document(page_content=text, metadata=metadata or {})
        splits = self.text_splitter.split_documents([doc])
        self.vectorstore.add_documents(splits)
        self.vectorstore.persist()
    
    def search(self, query: str, k: int = 5) -> List[Document]:
        """
        搜索相关文档
        
        Args:
            query: 查询文本
            k: 返回结果数量
        
        Returns:
            相关文档列表
        """
        return self.vectorstore.similarity_search(query, k=k)
    
    def search_with_score(self, query: str, k: int = 5) -> List[tuple]:
        """
        搜索相关文档并返回相似度分数
        
        Args:
            query: 查询文本
            k: 返回结果数量
        
        Returns:
            (文档, 分数) 元组列表
        """
        return self.vectorstore.similarity_search_with_score(query, k=k)
