import Button from './Button';

interface Props {
  setCube: (cube: string) => void;
  onSolve: () => void;
  isLoading: boolean;
}

function Options({ setCube, onSolve, isLoading }: Props) {
  return (
    <>
      <input
        /* Input */
        placeholder="54-Character Cube String"
        aria-label="Cube string"
        className={
          'h-10 w-full max-w-xl rounded-md border border-line bg-surface px-4 font-mono text-sm ' +
          'placeholder:font-sans placeholder:text-muted focus:border-blue-500 focus:outline-none ' +
          'focus:ring-1 focus:ring-blue-500'
        }
        onChange={event => setCube(event.target.value)}
      />
      <Button isLoading={isLoading} loadingText="Solving" color="blue" onClick={onSolve}>
        Solve
      </Button>
    </>
  );
}

export default Options;
