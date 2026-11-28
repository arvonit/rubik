'use client';

import { useState } from 'react';
import Cube from './Cube';
import Options from './Options';
import Results from './Results';

export default function Solver() {
  const DEFAULT_CUBE = 'RRRRRRRRRBBBBBBBBBWWWWWWWWWGGGGGGGGGYYYYYYYYYOOOOOOOOO';

  // State variables

  const [cube, setCube] = useState(DEFAULT_CUBE);
  const [selectedColor, setSelectedColor] = useState('');
  const [showAlert, toggleAlert] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [alertText, setAlertText] = useState('');
  const [originalCube, setOriginalCube] = useState('');
  const [moves, setMoves] = useState([]);
  const [timeToSolve, setTimeToSolve] = useState(0);
  // Changing this remounts Options, which clears the cube string input
  const [resetCount, setResetCount] = useState(0);

  function onReset() {
    setCube(DEFAULT_CUBE);
    setSelectedColor('');
    toggleAlert(false);
    setOriginalCube('');
    setMoves([]);
    setTimeToSolve(0);
    setResetCount(resetCount + 1);
  }

  function onSolve() {
    if (showAlert) {
      return;
    }

    setIsLoading(true);
    toggleAlert(false);

    fetch(`/api/solve?cube=${cube}`)
      .then(response => response.json())
      .then(response => {
        if (response.error !== undefined) {
          setAlertText(response.error);
          toggleAlert(true);
          return;
        }

        setMoves(response.moves);
        setTimeToSolve(response.timeToSolve);
        setOriginalCube(cube);
        setCube(response.cube);
      })
      .catch(error => {
        setAlertText('Unable to connect to the server.');
        toggleAlert(true);
        console.error(error);
      })
      .finally(() => {
        setIsLoading(false);
      });
  }

  function validateCube(cubeString: string) {
    const cubeChars = new Set(['W', 'B', 'R', 'G', 'Y', 'O']);

    if (cubeString.length === 0) {
      cubeString = DEFAULT_CUBE;
    }

    if (cubeString.length > 0 && cubeString.length !== 54) {
      setAlertText('Cube string must be 54 characters long.');
      toggleAlert(true);
      return;
    }

    for (let i = 0; i < cubeString.length; i++) {
      const char = cubeString.charAt(i);

      if (!cubeChars.has(char)) {
        setAlertText(
          'The cube string argument contains invalid characters ' +
            `(i.e. something other than 'W', 'B', 'R', 'G', 'Y', 'O').`
        );
        toggleAlert(true);
        return;
      }
    }

    toggleAlert(false);
    setCube(cubeString);
  }

  return (
    // VStack
    <div className="flex w-full flex-col items-center gap-4">
      {showAlert && (
        // Alert
        <div
          role="alert"
          className={
            'flex w-full max-w-xl items-center gap-3 rounded-md bg-red-100 px-4 py-3 ' +
            'text-red-900 dark:bg-red-950 dark:text-red-200'
          }
        >
          {/* AlertIcon */}
          <svg className="size-5 shrink-0" viewBox="0 0 20 20" fill="currentColor" aria-hidden>
            <path
              fillRule="evenodd"
              d="M18 10a8 8 0 1 1-16 0 8 8 0 0 1 16 0Zm-8-5a.75.75 0 0 1 .75.75v4.5a.75.75 0 0 1-1.5 0v-4.5A.75.75 0 0 1 10 5Zm0 10a1 1 0 1 0 0-2 1 1 0 0 0 0 2Z"
              clipRule="evenodd"
            />
          </svg>
          {alertText}
        </div>
      )}

      <Cube
        cube={cube}
        setCube={validateCube}
        selectedColor={selectedColor}
        setSelectedColor={setSelectedColor}
      />

      {/* Show the results only if we do not get an error from the server */}
      {!showAlert && (
        <Results originalCube={originalCube} moves={moves} timeToSolve={timeToSolve} />
      )}

      <Options
        key={resetCount}
        setCube={validateCube}
        onSolve={onSolve}
        onReset={onReset}
        isLoading={isLoading}
      />
    </div>
  );
}
