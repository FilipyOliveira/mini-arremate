// import AuctionCard from "../components/AuctionCard";

// const MOCK_AUCTIONS = [
//   {
//     id: 1,
//     title: "Apartamento – Zona Sul SP",
//     address: "RUA MARIA ALEIXA DE ABREU, N. 109 APTO. 1208 BLOCO B, GOIANIA - CEP: 31950-025, BELO HORIZONTE - MINA...",
//     firstBidValue: 320000,
//     firstBidDate: "02/02/2026 10:00",
//     secondBidValue: 158884.11,
//     secondBidDate: "06/02/2026 10:00",
//     percentage: 48,
//     image: "https://cdn1.leilaoninja.com/leilao-imovel/15669-apartamento-com-63m2-e-vaga-na-saude-1-478228.webp"
//   },
//   {
//     id: 2,
//     title: "Casa – Belo Horizonte",
//     address: "RUA MARIA ALEIXA DE ABREU, N. 109 APTO. 1208 BLOCO B, GOIANIA - CEP: 31950-025, BELO HORIZONTE - MINA...",
//     firstBidValue: 450000,
//     firstBidDate: "02/02/2026 10:00",
//     secondBidValue: 211000,
//     secondBidDate: "06/02/2026 10:00",
//     percentage: 53.1,
//     image: "https://cdn-biasi.blueintra.com/images/lot/14/78/1000/1478427.jpg"
//   },
//   {
//     id: 3,
//     title: "Terreno – Interior de SP",
//     address: "RUA MARIA ALEIXA DE ABREU, N. 109 APTO. 1208 BLOCO B, GOIANIA - CEP: 31950-025, BELO HORIZONTE - MINA...",
//     firstBidValue: 180000,
//     firstBidDate: "02/02/2026 10:00",
//     secondBidValue: 100000,
//     secondBidDate: "06/02/2026 10:00",
//     percentage: 44.4,
//     image: "https://si9dados3.com.br/fotos/casarilfb/1701442013266170144201244520231130_140521.jpg"
//   }
// ];

// export default function Home() {
//   // Função para lidar com o clique no card
//   const handleCardClick = (auction) => {
//     // Armazena os dados do leilão para usar na próxima página
//     localStorage.setItem('selectedAuction', JSON.stringify(auction));
    
//     // Redireciona para a página de detalhes
//     window.location.href = `/detalhes.html?id=${auction.id}`;
    
//     // Alternativa: abrir em nova aba (descomente se preferir)
//     // window.open(`/detalhes.html?id=${auction.id}`, '_blank');
    
//     // Alternativa 2: se estiver usando hash router
//     // window.location.href = `/#/detalhes/${auction.id}`;
//   };

//   return (
//     <div>
//       <h2 className="text-3xl font-bold text-gray-800 mb-6">
//         Leilões disponíveis
//       </h2>

//       <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
//         {MOCK_AUCTIONS.map(auction => (
//           <AuctionCard 
//             key={auction.id} 
//             auction={auction} 
//             onClick={() => handleCardClick(auction)} // Passando a função de clique
//           />
//         ))}
//       </div>

      
      
//       {/* Apenas para desenvolvimento: botão para limpar localStorage */}
//       {/* <div className="mt-8 text-center">
//         <button 
//           onClick={() => {
//             localStorage.removeItem('selectedAuction');
//             console.log('LocalStorage limpo');
//           }}
//           className="px-4 py-2 bg-gray-200 text-gray-700 rounded text-sm hover:bg-gray-300"
//         >
//           Limpar localStorage (dev)
//         </button>
//       </div> */}
//     </div>
//   );
// }


////////////////////////////////
///
//////////////////////////////

import AuctionCard from "../components/AuctionCard";

const MOCK_AUCTIONS = [
  {
    id: '1',  // Mantém como string
    title: "Apartamento – Zona Sul SP",
    address: "RUA MARIA ALEIXA DE ABREU, N. 109 APTO. 1208 BLOCO B, GOIANIA - CEP: 31950-025, BELO HORIZONTE - MINA...",
    firstBidValue: 320000,
    firstBidDate: "02/02/2026 10:00",
    secondBidValue: 158884.11,
    secondBidDate: "06/02/2026 10:00",
    percentage: 48,
    image: "https://cdn1.leilaoninja.com/leilao-imovel/15669-apartamento-com-63m2-e-vaga-na-saude-1-478228.webp"
  },
  {
    id: '2',
    title: "Casa – Belo Horizonte",
    address: "RUA MARIA ALEIXA DE ABREU, N. 109 APTO. 1208 BLOCO B, GOIANIA - CEP: 31950-025, BELO HORIZONTE - MINA...",
    firstBidValue: 450000,
    firstBidDate: "02/02/2026 10:00",
    secondBidValue: 211000,
    secondBidDate: "06/02/2026 10:00",
    percentage: 53.1,
    image: "https://cdn-biasi.blueintra.com/images/lot/14/78/1000/1478427.jpg"
  },
  {
    id: '3',
    title: "Terreno – Interior de SP",
    address: "RUA MARIA ALEIXA DE ABREU, N. 109 APTO. 1208 BLOCO B, GOIANIA - CEP: 31950-025, BELO HORIZONTE - MINA...",
    firstBidValue: 180000,
    firstBidDate: "02/02/2026 10:00",
    secondBidValue: 100000,
    secondBidDate: "06/02/2026 10:00",
    percentage: 44.4,
    image: "https://si9dados3.com.br/fotos/casarilfb/1701442013266170144201244520231130_140521.jpg"
  }
];

export default function Home({ onPropertyClick }) {
  return (
    <div>
      <h2 className="text-3xl font-bold text-gray-800 mb-6">
        Leilões disponíveis
      </h2>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {MOCK_AUCTIONS.map(auction => (
          <AuctionCard 
            key={auction.id} 
            auction={auction} 
            onClick={() => onPropertyClick(auction.id)}  // CORRETO: passa apenas o ID
          />
        ))}
      </div>
      
      {/* Botão para ver mais imóveis (opcional) */}
      <div className="mt-8 text-center">
        <button className="px-6 py-3 bg-blue-600 text-white rounded-lg font-semibold hover:bg-blue-700 transition duration-200">
          Carregar mais imóveis
        </button>
      </div>
    </div>
  );
}