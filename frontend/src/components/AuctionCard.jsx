export default function AuctionCard({ auction, onClick }) {
  // Função de clique mais explícita
  const handleClick = () => {
    if (onClick) {
      onClick(auction); // ou onClick(auction.id) dependendo do que Home.jsx espera
    }
  };

  return (
    <div 
      className="bg-white rounded-lg shadow hover:shadow-md transition overflow-hidden hover:bg-[#f2f0f0] cursor-pointer"
      onClick={handleClick} // Usa a função separada
      role="button"
      tabIndex={0}
      onKeyDown={(e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          handleClick();
          e.preventDefault();
        }
      }}
    >
      {/* ... resto do código permanece igual ... */}
      <img
        src={auction.image}
        alt={auction.title}
        className="h-48 w-full object-cover"
      />
      <div className="p-4 space-y-3">
        <div className="text-sm font-semibold text-gray-700">
          Caixa FGTS Leilão SFI
        </div>
        <h2 className="text-lg font-semibold text-gray-800">
          {auction.title}
        </h2>
        <p className="text-gray-500 text-sm break-words">
          {auction.address}
        </p>
        <div className="flex items-center justify-between">
          <div className="text-3xl font-bold text-green-600">
            R$ {auction.firstBidValue?.toLocaleString("pt-BR", { minimumFractionDigits: 2 })}
          </div>
          <div className="text-2xl font-bold text-blue-600">
            -{auction.percentage}%
          </div>
        </div>
        <div className="flex justify-between pt-2">
          <span className="text-gray-600">1ª Praça:</span>
          <div className="text-right">
            <div className="font-semibold">{auction.firstBidDate}</div>
            <div className="text-green-600 font-bold">
              R$ {auction.firstBidValue?.toLocaleString("pt-BR", { minimumFractionDigits: 2 })}
            </div>
          </div>
        </div>
        <div className="flex justify-between pt-2">
          <span className="text-gray-600">2ª Praça:</span>
          <div className="text-right">
            <div className="font-semibold">{auction.secondBidDate}</div>
            <div className="text-green-600 font-bold">
              R$ {auction.secondBidValue?.toLocaleString("pt-BR", { minimumFractionDigits: 2 })}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}