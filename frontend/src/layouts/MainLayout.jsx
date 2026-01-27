import React from 'react';
import logoMain from '../assets/Imagem_do_WhatsApp_de_2025-08-21_à_s__16.06.35_4f429191-removebg-preview.png';

export default function MainLayout({ children }) {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 py-1.5 px-8">
        {/* O segredo está nestas classes: flex, items-center e justify-between */}
        <div className="max-w-7xl mx-auto flex items-center justify-between gap-4">
          
          {/* 1. Área da Logo */}
          <a href="/" className="flex-shrink-0">
            <img 
              src={logoMain} 
              alt="Sigura Invest" 
              className="h-13 w-auto object-contain cursor-pointer hover:opacity-90 transition-opacity" 
            />
          </a>


          {/* 2. Menu de Navegação - Centralizado */}
          <nav className="hidden lg:block">
            <ul className="flex flex-wrap justify-center gap-x-6 gap-y-2 text-sm font-medium text-gray-600">
              <li><a href="#" className="hover:text-orange-500 transition-colors">Encontre seu imóvel</a></li>
              <li><a href="#" className="hover:text-orange-500 transition-colors">Imóveis Caixa</a></li>
              <li><a href="#" className="hover:text-orange-500 transition-colors">Financiamento</a></li>
              <li><a href="#" className="hover:text-orange-500 transition-colors">Leiloeiros Parceiros</a></li>
              <li><a href="#" className="hover:text-orange-500 transition-colors">Quem Somos</a></li>
              <li><a href="#" className="hover:text-orange-500 transition-colors">Blog</a></li>
              <li><a href="#" className="hover:text-orange-500 transition-colors">Contato</a></li>
            </ul>
          </nav>

          {/* 3. Ações do Usuário (Login / Cadastro) */}
          <div className="flex items-center gap-4 flex-shrink-0">
            <a href="#" className="text-sm font-semibold text-gray-600 hover:text-gray-900">Login</a>
            <a href="#" className="bg-[#f28958] text-white px-5 py-2 rounded-md font-bold text-sm hover:bg-[#e07647] transition-all whitespace-nowrap">
              Cadastre-se
            </a>
          </div>

        </div>
      </header>

      {/* Conteúdo Dinâmico */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        {children}
      </main>
    </div>
  );
}

