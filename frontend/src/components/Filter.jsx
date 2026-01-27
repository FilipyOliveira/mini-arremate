import { Select } from "flowbite-react";

export function Filter({ value, onChange }) {
  return (
    <Select value={value} onChange={(e) => onChange(e.target.value)}>
      <option value="">Todos</option>
      <option value="Aberto">Aberto</option>
      <option value="Encerrado">Encerrado</option>
    </Select>
  );
}
