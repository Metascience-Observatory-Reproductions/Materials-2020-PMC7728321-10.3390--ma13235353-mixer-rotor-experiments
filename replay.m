% Regenerate Table 6 of PMC7728321 (Wang K., et al., Materials 2020, 13(23), 5353).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the
% first two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first = rand(1, 2);                    % check: 0.8147 0.9058 (counted among the earlier draws)
rand(2068, 1);                         % the rest of the 2070 earlier draws, use unknown
mooney_opt     = 80.9 + 6.5*rand(30, 1);   % draws 2070-2099
mooney_before  = 82.8 + 9.5*rand(30, 1);   % draws 2100-2129
rand(120, 1);                              % draws 2130-2249, not found in the paper
density_opt    = 1.10 + 0.06*rand(30, 1);  % draws 2250-2279
density_before = 1.10 + 0.10*rand(30, 1);  % draws 2280-2309
rand(924, 1);                              % draws 2310-3233, not found in the paper
cb_opt         = 7.8 + 0.7*rand(30, 1);    % draws 3234-3263
cb_before      = 7.0 + 1.2*rand(30, 1);    % draws 3264-3293

G = [mooney_opt mooney_before density_opt density_before cb_opt cb_before];
P = dlmread('table6.csv', ',', [1 1 30 6]);   % rows 1-30, the six value columns
dec = [2 2 3 3 1 1];                            % decimals of each column in the paper
fprintf('first draws: %.4f %.4f\n\n', first);

ok = false(30, 6);
for j = 1:6
  s = 10^dec(j);
  ok(:, j) = round(s*G(:, j)) == round(s*P(:, j));
end
ok(21, 4) = false;                     % row 21, density before optimization: not claimed
nc = 30*6 - 1;
[r, c] = find(~ok);
for k = 1:numel(r)
  fprintf('not reproduced: row %d, column %d: published %.4f, generated %.6f\n', ...
          r(k), c(k), P(r(k), c(k)), G(r(k), c(k)));
end

% summary rows: mean, sample SD (MATLAB's std) and C.V, from the unrounded draws
mu = mean(G); sd = std(G); cv = 100*sd./mu;
pmu = [84.49 88.4 1.131 1.141 8.1 7.7];
psd = [1.92 2.86 0.0189 0.0306 0.19 0.33];
pcv = [2.28 3.23 1.67 2.68 2.31 4.24];
dmu = [2 1 3 3 1 1]; dsd = [2 2 4 4 2 2];
sok = 0;
for j = 1:6
  sok = sok + (round(mu(j)*10^dmu(j)) == round(pmu(j)*10^dmu(j))) ...
            + (round(sd(j)*10^dsd(j)) == round(psd(j)*10^dsd(j))) ...
            + (round(cv(j)*100) == round(pcv(j)*100));
end
fprintf('data cells: %d of %d claimed cells reproduced (row 21 density before optimization not claimed)\n', nnz(ok), nc);
fprintf('summary rows (mu, sigma, C.V): %d of 18 reproduced\n', sok);
fprintf('\n%d of %d claimed cells of Table 6 reproduced in MATLAB/Octave.\n', nnz(ok) + sok, nc + 18);
