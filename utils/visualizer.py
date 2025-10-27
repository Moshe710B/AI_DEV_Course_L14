"""
Visualizer Module

Creates visualizations for vector distance analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from typing import List, Dict, Any
import os
from textwrap import wrap


def create_distance_visualization(
    metrics: Dict[str, Any],
    output_path: str,
    config: dict
) -> None:
    """
    Create a comprehensive visualization of distance metrics.

    Args:
        metrics: Metrics dictionary from vector_analyzer
        output_path: Path to save the visualization
        config: Configuration dictionary

    Raises:
        IOError: If visualization cannot be saved
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Get configuration
    fig_size = tuple(config['visualization']['figure_size'])
    dpi = config['visualization']['dpi']
    colors = config['visualization']['colors']

    # Create figure with subplots
    fig = plt.figure(figsize=fig_size)
    gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)

    # Color mapping based on similarity
    def get_color(similarity: float) -> str:
        if similarity >= 0.8:
            return colors['high_similarity']
        elif similarity >= 0.5:
            return colors['medium_similarity']
        else:
            return colors['low_similarity']

    bar_colors = [get_color(s) for s in metrics['per_sentence_similarities']]

    # 1. Bar chart of per-sentence distances
    ax1 = fig.add_subplot(gs[0, :])
    sentence_indices = list(range(1, metrics['num_sentences'] + 1))
    ax1.bar(sentence_indices, metrics['per_sentence_distances'], color=bar_colors, alpha=0.7, edgecolor='black')
    ax1.axhline(y=metrics['average_distance'], color='red', linestyle='--', linewidth=2, label='Average Distance')
    ax1.set_xlabel('Sentence Number', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Cosine Distance', fontsize=12, fontweight='bold')
    ax1.set_title('Per-Sentence Vector Distance (Original vs Retranslated)', fontsize=14, fontweight='bold')
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)

    # 2. Histogram of similarity distribution
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.hist(metrics['per_sentence_similarities'], bins=20, color='steelblue', alpha=0.7, edgecolor='black')
    ax2.axvline(x=metrics['average_similarity'], color='red', linestyle='--', linewidth=2, label='Mean')
    ax2.set_xlabel('Similarity Score', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Frequency', fontsize=11, fontweight='bold')
    ax2.set_title('Similarity Distribution', fontsize=12, fontweight='bold')
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)

    # 3. Summary statistics box
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.axis('off')

    summary_text = f"""
SUMMARY STATISTICS

Overall Score: {metrics['overall_score']:.3f}
Quality: {metrics['similarity_level']}

Average Distance: {metrics['average_distance']:.3f}
Average Similarity: {metrics['average_similarity']:.3f}

Best Match: {metrics['min_distance']:.3f}
Worst Match: {metrics['max_distance']:.3f}
Std Deviation: {metrics['std_distance']:.3f}

Total Sentences: {metrics['num_sentences']}
    """

    ax3.text(0.1, 0.9, summary_text.strip(), transform=ax3.transAxes,
             fontsize=11, verticalalignment='top', fontfamily='monospace',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    # 4. Similarity category pie chart
    ax4 = fig.add_subplot(gs[2, 0])
    high = sum(1 for s in metrics['per_sentence_similarities'] if s >= 0.8)
    medium = sum(1 for s in metrics['per_sentence_similarities'] if 0.5 <= s < 0.8)
    low = sum(1 for s in metrics['per_sentence_similarities'] if s < 0.5)

    categories = []
    sizes = []
    colors_list = []

    if high > 0:
        categories.append(f'High\n(≥0.8)\n{high}')
        sizes.append(high)
        colors_list.append(colors['high_similarity'])
    if medium > 0:
        categories.append(f'Medium\n(0.5-0.8)\n{medium}')
        sizes.append(medium)
        colors_list.append(colors['medium_similarity'])
    if low > 0:
        categories.append(f'Low\n(<0.5)\n{low}')
        sizes.append(low)
        colors_list.append(colors['low_similarity'])

    if sizes:
        ax4.pie(sizes, labels=categories, colors=colors_list, autopct='%1.1f%%',
                startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
        ax4.set_title('Similarity Categories', fontsize=12, fontweight='bold')

    # 5. Top 5 best and worst matches
    ax5 = fig.add_subplot(gs[2, 1])
    ax5.axis('off')

    # Get top 5 best and worst
    sorted_indices = np.argsort(metrics['per_sentence_distances'])
    best_5 = sorted_indices[:min(5, len(sorted_indices))]
    worst_5 = sorted_indices[-min(5, len(sorted_indices)):][::-1]

    match_text = "BEST MATCHES\n"
    for idx in best_5:
        match_text += f"  #{idx+1}: {metrics['per_sentence_similarities'][idx]:.3f}\n"

    match_text += "\nWORST MATCHES\n"
    for idx in worst_5:
        match_text += f"  #{idx+1}: {metrics['per_sentence_similarities'][idx]:.3f}\n"

    ax5.text(0.1, 0.9, match_text.strip(), transform=ax5.transAxes,
             fontsize=10, verticalalignment='top', fontfamily='monospace',
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))

    # Main title
    fig.suptitle('Turing Translation Machine - Vector Distance Analysis',
                 fontsize=16, fontweight='bold', y=0.98)

    # Save figure
    try:
        plt.savefig(output_path, dpi=dpi, bbox_inches='tight')
        print(f"✓ Visualization saved to: {output_path}")
    except IOError as e:
        raise IOError(f"Failed to save visualization to {output_path}: {str(e)}")
    finally:
        plt.close()


def create_side_by_side_comparison(
    original_sentences: List[str],
    retranslated_sentences: List[str],
    distances: List[float],
    output_path: str = None,
    max_display: int = 10
) -> str:
    """
    Create a side-by-side text comparison of original and retranslated sentences.

    Args:
        original_sentences: List of original sentences
        retranslated_sentences: List of retranslated sentences
        distances: List of distance values for each pair
        output_path: Optional path to save the comparison (as text file)
        max_display: Maximum number of sentences to display (default: 10)

    Returns:
        Formatted comparison string
    """
    output = []
    output.append("\n" + "=" * 100)
    output.append("SIDE-BY-SIDE SENTENCE COMPARISON")
    output.append("=" * 100 + "\n")

    num_to_display = min(max_display, len(original_sentences))

    for i in range(num_to_display):
        similarity = 1 - distances[i]

        # Determine quality indicator
        if similarity >= 0.8:
            quality = "✓✓✓ Excellent"
        elif similarity >= 0.6:
            quality = "✓✓ Good"
        elif similarity >= 0.4:
            quality = "✓ Moderate"
        else:
            quality = "✗ Poor"

        output.append(f"Sentence #{i+1} | Similarity: {similarity:.3f} | {quality}")
        output.append("-" * 100)

        # Wrap long sentences for better readability
        orig_wrapped = "\n         ".join(wrap(original_sentences[i], width=85))
        retrans_wrapped = "\n         ".join(wrap(retranslated_sentences[i], width=85))

        output.append(f"ORIGINAL: {orig_wrapped}")
        output.append(f"RETRANS:  {retrans_wrapped}")
        output.append("")

    if len(original_sentences) > max_display:
        output.append(f"... and {len(original_sentences) - max_display} more sentences")
        output.append("")

    output.append("=" * 100 + "\n")

    result = "\n".join(output)

    # Save to file if path provided
    if output_path:
        try:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result)
            print(f"✓ Comparison saved to: {output_path}")
        except IOError as e:
            print(f"Warning: Could not save comparison to {output_path}: {str(e)}")

    return result


def create_preview(sentences: List[str], max_lines: int = 5) -> str:
    """
    Create a preview of sentences for display.

    Args:
        sentences: List of sentences
        max_lines: Maximum number of sentences to preview

    Returns:
        Formatted preview string
    """
    preview = []
    num_to_show = min(max_lines, len(sentences))

    for i in range(num_to_show):
        # Truncate very long sentences
        sentence = sentences[i]
        if len(sentence) > 100:
            sentence = sentence[:97] + "..."
        preview.append(f"{i+1}. {sentence}")

    if len(sentences) > max_lines:
        preview.append(f"... and {len(sentences) - max_lines} more sentences")

    return "\n".join(preview)
